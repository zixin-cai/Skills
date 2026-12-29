"""Render local PDF pages and index text. Verify inferred order, equations and tables."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from statistics import median

import pymupdf as pdf


def selection(spec, count):
    if spec is None:
        return range(1, count + 1)
    numbers = set()
    for token in spec.split(","):
        match = re.fullmatch(r"([0-9]+)(?:-([0-9]+))?", token.strip())
        if not match:
            raise ValueError("Use a page selection such as 1-3,5")
        a = int(match[1])
        b = int(match[2] or a)
        if not 1 <= a <= b <= count:
            raise ValueError(f"Page selection outside 1–{count} or reversed range")
        numbers.update(range(a, b + 1))
    return sorted(numbers)


def ordered(lines, width, tables=()):
    # Choose a central gutter with aligned text on both sides. Spanning lines break sections.
    def position(line):
        x, y, r, b = line["bbox"]
        return ((y + b) / 2, x)

    lines = sorted(lines, key=position)
    if len(lines) < 2:
        return lines, False
    typical = median(item["bbox"][3] - item["bbox"][1] for item in lines)

    def side(line, cut):
        x, y, r, b = line["bbox"]
        # Read ruled tables spanning the gutter by row, even on a two-column page.
        for table in tables:
            l, t, r2, bottom = table["bbox"]
            if l < cut < r2 and t <= (y+b)/2 <= bottom and l <= (x+r)/2 <= r2:
                return 0
        if b - y > 1.35 * typical and x < width * .2:
            return 0
        return -1 if r <= cut else 1 if x >= cut else 0

    def score(cut):
        left = [position(item)[0] for item in lines if side(item, cut) < 0]
        right = [position(item)[0] for item in lines if side(item, cut) > 0]
        i = j = pairs = 0
        while i < len(left) and j < len(right):
            delta = left[i] - right[j]
            if abs(delta) <= .65 * typical:
                pairs += 1
                i += 1
                j += 1
            elif delta < 0:
                i += 1
            else:
                j += 1
        return pairs, -abs(cut - width / 2)
    cut = max((width * i / 100 for i in range(35, 66)), key=score)
    result, left, right = [], [], []
    two = False
    for line in lines + [None]:
        which = side(line, cut) if line else 0
        if which:
            (left if which < 0 else right).append(line)
            continue
        if (left and right and left[0]["bbox"][1] < right[-1]["bbox"][3]
                and right[0]["bbox"][1] < left[-1]["bbox"][3]):
            result.extend(left + right)
            two = True
        else:
            result.extend(sorted(left + right, key=position))
        left, right = [], []
        if line:
            result.append(line)
    return result, two


def vision(path, w, h):
    proc = subprocess.run(
        ["/usr/bin/osascript", "-l", "JavaScript", str(Path(__file__).with_name("vision.js")),
         str(path.resolve())], capture_output=True, text=True, check=True, timeout=90)
    return [{"text": text, "confidence": confidence,
             "bbox": [round(max(0, x) * w, 2), round(max(0, 1-y-dy) * h, 2),
                      round(min(1, x+dx) * w, 2), round(min(1, 1-y) * h, 2)]}
            for text, confidence, x, y, dx, dy in json.loads(proc.stdout) if text.strip()]


def extract(page, out, force):
    number = page.number + 1
    image = f"page-{number:04d}.png"
    w, h = page.rect.width, page.rect.height
    scale = min(2.5, 4000 / max(w, h))
    pix = page.get_pixmap(matrix=pdf.Matrix(scale, scale), alpha=False)
    with (out / image).open("xb") as f:
        f.write(pix.tobytes("png"))

    def box(coords):
        rect = (pdf.Rect(coords) * page.rotation_matrix) & page.rect
        return [round(v, 2) for v in rect]

    review = []
    native = []
    blocks = page.get_text("dict", flags=pdf.TEXTFLAGS_DICT & ~pdf.TEXT_PRESERVE_IMAGES)
    for block in blocks["blocks"]:
        for line in block.get("lines", []):
            text = "".join(span["text"] for span in line["spans"]).strip()
            if text:
                native.append({"text": text, "bbox": box(line["bbox"])})
    images = [box(item["bbox"]) for item in page.get_image_info()]
    paths = page.get_drawings()
    tables = []
    if paths:
        review.append("Check vector graphics, table rules and outlined text")
        if page.rotation:
            review.append("Automatic table extraction skipped on a rotated page")
        else:
            try:
                for table in page.find_tables(strategy="lines_strict", paths=paths).tables:
                    tables.append({"bbox": box(table.bbox), "rows": table.extract()})
            except Exception as error:
                review.append(f"Table detection failed ({type(error).__name__})")
    if tables:
        review.append("Check table rows, columns, units and merged cells")
    if images:
        review.append("Check figures, captions and text inside figures")
    if native and any((r-x)*(b-y) > .5*w*h for x, y, r, b in images):
        review.append("A large image overlaps a text layer. Compare with --ocr")
    ocr = []
    attempted = force or (not native and bool(images or paths))
    if attempted:
        try:
            ocr = vision(out / image, w, h)
            review.append("Check OCR characters and line breaks" if ocr else "OCR returned no text")
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            review.append(f"Local Vision OCR failed ({type(error).__name__})")
            if getattr(error, "stderr", None):
                print(error.stderr, file=sys.stderr)
    lines, two = ordered(native or ocr, w, tables)
    if not lines:
        review.append("No usable text. Inspect the page image")
    if two or page.rotation:
        review.append("Check column order, section breaks and reading direction")
    if any("\ufffd" in item["text"] for item in lines):
        review.append("Missing glyphs. Check the character mapping")
    for item in lines:
        if re.search(r"[=≈≠≤≥∑∫√∞±∂∇∏×÷∈→∝^²³]", item["text"]):
            item["formula_candidate"] = True
    if any(line.get("formula_candidate") for line in lines):
        review.append("Possible equation. Check subscripts, superscripts and operators against the page image")
    return dict(page=number, label=page.get_label() or None, rotation=page.rotation,
                image=image, size_pt=[w, h], size_px=[pix.width, pix.height],
                source="native" if native else "vision" if ocr else "none",
                lines=lines, two_columns=two, images=images, tables=tables,
                ocr_attempted=attempted, ocr_comparison=ordered(ocr, w, tables)[0] if native else [],
                review=review)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--out", required=True, type=Path, help="New directory under an existing parent")
    parser.add_argument("--pages", help="One-based physical pages such as 1-3,5, sorted and deduplicated")
    parser.add_argument("--ocr", action="store_true", help="Run local Vision on every selected page, retaining native text where available")
    args = parser.parse_args()
    with pdf.open(args.input) as doc:
        if not doc.is_pdf or doc.needs_pass or not len(doc):
            raise ValueError("A readable, nonempty PDF is required")
        pages = selection(args.pages, len(doc))
        args.out.mkdir(mode=0o700)
        index = dict(file=args.input.name, page_count=len(doc), pages=[],
                     bbox="displayed page, pt, top-left origin, [left, top, right, bottom]")
        with (args.out / "document.md").open("x", encoding="utf-8") as md:
            md.write("# Textbook excerpts\n\nReading order is inferred. Check equations, figures, tables and quotations against the page images. Some issues may be unflagged.\n")
            for number in pages:
                data = extract(doc[number - 1], args.out, args.ocr)
                index["pages"].append(data)
                md.write(f"\n## [PDF page {number}]({data['image']}) · {data['source']}\n\n")
                if data["review"]:
                    md.write("Review ‧ " + " • ".join(data["review"]) + "\n\n")
                # Indent extracted text to prevent Markdown from loading remote images or interpreting HTML.
                for item in data["lines"]:
                    for line in item["text"].splitlines():
                        md.write("    " + line + "\n")
        with (args.out / "index.json").open("x", encoding="utf-8") as f:
            json.dump(index, f, ensure_ascii=False, indent=2, allow_nan=False)
        print(f"Extracted {len(pages)} page(s). Flagged {sum(bool(p['review']) for p in index['pages'])} for review.")
        if any(p["ocr_attempted"] and not (p["source"] == "vision" or p["ocr_comparison"])
               for p in index["pages"]):
            print("OCR returned no text on some pages. Page images and available text were retained. See index.json.", file=sys.stderr)
            return 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, pdf.FileDataError) as exc:
        sys.exit(f"Extraction failed. Existing files were left intact. {exc}")
