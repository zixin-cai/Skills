"""Exercise the real CLI on synthetic pages in a new directory and keep them for visual review."""
import json
import subprocess
import sys
from pathlib import Path

import pymupdf as pdf


def fixture(target):
    doc = pdf.open()
    page = doc.new_page(width=600, height=720)
    for y, section in [(50, "A"), (180, "B")]:
        page.insert_text((190, y), f"Section {section} across columns", fontsize=20)
        for i in (1, 2, 3):
            for x, side in [(340, "Right"), (40, "Left")]:
                page.insert_text((x, y + i*25), f"{side} {section}{i}", fontsize=13)
    page.insert_text((215, 320), "Equation (1)   E = mc^2", fontsize=16)
    for y, step in [(360, 90), (460, 260)]:
        for x in [40, 40 + step, 40 + 2*step]:
            page.draw_line((x, y), (x, y+80))
        for row_y in [y, y+40, y+80]:
            page.draw_line((40, row_y), (40+2*step, row_y))
        for i, row in enumerate([["Day", "Value"], ["Friday", "42"]]):
            for j, cell in enumerate(row):
                page.insert_text((50+(step+10)*j, y+25+40*i), cell)
    page.insert_text((40, 580), "![test](https://example.invalid/image)")
    scan = pdf.open()
    printed = scan.new_page(width=450, height=320)
    printed.insert_text((60, 80), "Scan test 12345", fontsize=24)
    printed.insert_text((60, 135), "教材示例", fontsize=24, fontname="china-s")
    image = printed.get_pixmap(matrix=pdf.Matrix(3, 3)).tobytes("png")
    page = doc.new_page(width=450, height=320)
    page.insert_image(page.rect, stream=image)
    assert not page.get_text()
    doc.new_page()
    page = doc.new_page(width=450, height=320)
    page.insert_text((70, 120), "Rotation")
    page.set_rotation(90)
    doc.set_page_labels([{"startpage": 0, "style": "r", "firstpagenum": 1}])
    doc.save(target)


def verify(root):
    root.mkdir(mode=0o700)
    target = root / "样张 1.pdf"
    fixture(target)
    original = target.read_bytes()

    def run(dest, *flags, code=0):
        out = root / dest
        args = [sys.executable, "-B", Path(__file__).with_name("extract_pdf.py"),
                target, "--out", out, *flags]
        result = subprocess.run(args, text=True, capture_output=True)
        assert result.returncode == code, (result.returncode, result.stdout, result.stderr)
        if code != 1:
            return json.loads((out / "index.json").read_text())["pages"]

    pages = run("result", "--pages", "4,1-2,1")
    assert [p["page"] for p in pages] == [1, 2, 4]
    first, scan, rotated = pages
    assert first["two_columns"] and first["label"] == "i"
    expected = []
    for section in "AB":
        expected.append(f"Section {section} across columns")
        expected.extend(f"{side} {section}{i}" for side in ["Left", "Right"] for i in (1, 2, 3))
    assert [line["text"] for line in first["lines"][:14]] == expected, first
    assert first["lines"][14]["formula_candidate"]
    assert [item["text"] for item in first["lines"][15:23]] == ["Day", "Value", "Friday", "42"] * 2
    assert [t["rows"] for t in first["tables"]] == [[["Day", "Value"], ["Friday", "42"]]] * 2
    assert scan["source"] == "vision" and scan["images"] and scan["review"], scan
    assert [line["text"].replace(" ", "") for line in scan["lines"]] == ["Scantest12345", "教材示例"], scan
    assert rotated["size_pt"] == [320, 450] and rotated["rotation"] == 90
    for p in pages:
        pix = pdf.Pixmap(str(root / "result" / p["image"]))
        assert [pix.width, pix.height] == p["size_px"]
        for item in p["lines"]:
            w, h = p["size_pt"]
            x, y, r, b = item["bbox"]
            assert 0 <= x < r <= w and 0 <= y < b <= h
            clip = pdf.IRect(int(x*pix.width/w), int(y*pix.height/h),
                             int(r*pix.width/w), int(b*pix.height/h))
            assert any(pix.pixel(i, j)[0] < 150 for i in range(clip.x0, clip.x1)
                       for j in range(clip.y0, clip.y1)), item
    md = (root / "result" / "document.md").read_text()
    assert "\n    ![test]" in md and "教材示例" in md
    assert [md.index(line) for line in expected] == sorted(md.index(line) for line in expected)
    run("result", code=1)
    assert (root / "result" / "document.md").read_text() == md
    for spec in ["0", "2-1", "5", "1,", ""]:
        run("bad", "--pages", spec, code=1)
        assert not (root / "bad").exists()
    blank, = run("empty", "--pages", "3")
    assert blank["source"] == "none" and blank["review"] and not blank["ocr_attempted"]
    compare, = run("compare", "--ocr", "--pages", "1")
    assert compare["source"] == "native" and compare["ocr_comparison"]
    assert compare["lines"] == first["lines"]
    empty, = run("forced_empty", "--ocr", "--pages", "3", code=2)
    assert empty["ocr_attempted"] and empty["source"] == "none"
    assert target.read_bytes() == original
    print("Local PDF and Vision checks passed")


def test_local_pdf(tmp_path):
    verify(tmp_path / "samples")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
