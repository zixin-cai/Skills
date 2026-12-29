#!/usr/bin/env python3
"""Offline checks for self-contained UTF-8 HTML proofs. Requires Playwright Chromium."""
import argparse
import json
import sys
from pathlib import Path

from playwright.sync_api import Error, sync_playwright

URL = "https://review.invalid/"
CSP = ("sandbox; default-src 'none'; style-src 'unsafe-inline'; img-src data:; "
       "base-uri 'none'; form-action 'none'; frame-ancestors 'none'")

# Only this local expression runs via DevTools. Page scripts stay disabled.
INSPECT = r"""() => {
  const root = document.documentElement;
  const width = root.clientWidth, height = root.scrollHeight;
  const issues = [], seen = new Set();
  const box = r => [r.x, r.y, r.width, r.height].map(Math.round);
  function path(el) {
    const parts = [];
    for (; el && el !== root; el = el.parentElement) {
      const i = Array.prototype.indexOf.call(el.parentElement.children, el) + 1;
      parts.unshift(el.localName + ':nth-child(' + i + ')');
    }
    return 'html > ' + parts.join(' > ');
  }
  function add(kind, el, r, details) {
    const selector = path(el), key = kind + selector;
    if (seen.has(key)) return;
    seen.add(key);
    issues.push({kind, selector, xywh:box(r), ...details});
  }

  // Restrict the estimate to opaque sRGB text over a simple background chain.
  function luminance(color) {
    const m = /^rgb\((\d+), (\d+), (\d+)\)$/.exec(color);
    if (!m) return null;
    return m.slice(1).reduce((sum, v, i) => {
      const c = v / 255;
      return sum + [0.2126, 0.7152, 0.0722][i] *
        (c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4);
    }, 0);
  }
  let textRuns = 0, estimated = 0;
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let node; node = walker.nextNode();) {
    const el = node.parentElement;
    if (!node.data.trim() || !(el instanceof HTMLElement)) continue;
    const style = getComputedStyle(el);
    if (style.visibility !== 'visible' || parseFloat(style.fontSize) === 0) continue;
    const range = document.createRange();
    range.selectNodeContents(node);
    const rects = [...range.getClientRects()].filter(r => r.width && r.height);
    if (!rects.length) continue;

    let bg = null, simple = style.textShadow === 'none' &&
      style.webkitTextFillColor === style.color, invisible = false, clip = null;
    for (let a = el; a; a = a.parentElement) {
      const s = getComputedStyle(a);
      if (+s.opacity === 0) { invisible = true; break; }
      if (+s.opacity !== 1 || s.mixBlendMode !== 'normal' || s.filter !== 'none' ||
          s.backgroundImage !== 'none') simple = false;
      if (!bg && s.backgroundColor !== 'rgba(0, 0, 0, 0)') bg = s.backgroundColor;
      if (clip || a === root || s.display === 'inline' || s.display === 'contents') continue;
      const x = ['hidden','clip'].includes(s.overflowX);
      const y = ['hidden','clip'].includes(s.overflowY);
      if (!x && !y) continue;
      const b = a.getBoundingClientRect();
      const left = b.left + a.clientLeft, top = b.top + a.clientTop;
      const outside = rects.find(r =>
        (x && (r.left < left-1 || r.right > left+a.clientWidth+1)) ||
        (y && (r.top < top-1 || r.bottom > top+a.clientHeight+1)));
      if (outside) clip = {ancestor:a, outside};
    }
    if (invisible) continue;
    textRuns++;
    if (clip) add('text_clip', el, clip.outside, {container:path(clip.ancestor)});
    if (!simple) continue;
    const fg = luminance(style.color), back = luminance(bg || 'rgb(255, 255, 255)');
    if (fg === null || back === null) continue;
    estimated++;
    const size = parseFloat(style.fontSize);
    const threshold = size >= 24 || (+style.fontWeight >= 700 && size >= 56/3) ? 3 : 4.5;
    const ratio = (Math.max(fg,back)+.05)/(Math.min(fg,back)+.05);
    if (ratio < threshold) add('contrast',el,rects[0], {
      foreground:style.color, background:bg || 'white (assumed)', ratio:+ratio.toFixed(3), threshold
    });
  }
  if (root.scrollWidth > width) {
    issues.unshift({kind:'horizontal_scroll', selector:'html', excess:root.scrollWidth-width});
    for (const el of document.body.querySelectorAll('*')) {
      const r = el.getBoundingClientRect();
      if (r.width && r.height && (r.left < -1 || r.right > width+1))
        add('outside_viewport', el, r, {});
    }
  }
  return {width, height, scrollWidth:root.scrollWidth, textRuns, estimated,
    scripts:document.scripts.length, issues};
}"""


def review(browser, html, out, width):
    context = browser.new_context(viewport={"width": width, "height": 900},
                                  java_script_enabled=False, offline=True,
                                  service_workers="block", accept_downloads=False)
    served = False
    blocked = 0
    policy_blocks = 0

    def watch_policy(message):
        nonlocal policy_blocks
        if "Content Security Policy" in message.text:
            policy_blocks += 1

    def intercept(route):
        nonlocal served, blocked
        req = route.request
        if not served and req.url == URL and req.resource_type == "document":
            served = True
            route.fulfill(body=html, content_type="text/html; charset=utf-8",
                          headers={"Content-Security-Policy": CSP, "X-DNS-Prefetch-Control": "off"})
        else:
            blocked += 1
            route.abort()

    try:
        context.route("**/*", intercept)
        page = context.new_page()
        page.on("console", watch_policy)
        page.set_default_timeout(10000)
        page.goto(URL)
        if not served or page.url != URL:
            raise ValueError("The sample did not load at the isolated preview URL.")
        data = page.evaluate(INSPECT)
        shot = f"{width}.png"
        # Keep the viewport width even if the document scrolls sideways.
        h = min(max(900, data["height"]), 12000)
        page.screenshot(path=out / shot, full_page=True,
                        clip={"x": 0, "y": 0, "width": width, "height": h})
        data.update(screenshot=shot, captureHeight=h, abortedRequests=blocked, policyBlocks=policy_blocks)
        warnings = []
        if not data["textRuns"]:
            warnings.append("No measurable text found. The page may be blank, image-only or script-dependent.")
        if data["scripts"]:
            warnings.append("Scripts are disabled. Check dynamic content separately.")
        if blocked or policy_blocks:
            warnings.append("Blocked resource requests may leave the preview incomplete.")
        if h < data["height"]:
            warnings.append("The screenshot covers only the first 12,000 CSS pixels of the page.")
        data.update(warnings=warnings)
        return data
    finally:
        context.close()


def run(source, out, widths):
    html = source.read_text(encoding="utf-8-sig")
    out.mkdir(parents=True, exist_ok=False)
    report = {"scope": "This static preview blocks scripts and external resources. Review the screenshots even if the inspector flags no issues. "
                       "Coordinates use CSS pixels. Solid-color estimates omit occlusion, layer blending and actual glyph shapes.",
              "views": []}
    with sync_playwright() as p:
        browser = p.chromium.launch(chromium_sandbox=True, args=["--disable-background-networking", "--no-proxy-server",
                                          "--host-resolver-rules=MAP * ~NOTFOUND"])
        try:
            for width in dict.fromkeys(widths):
                report["views"].append(review(browser, html, out, width))
        finally:
            browser.close()
    with (out / "report.json").open("x", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path, help="Local HTML sample to inspect offline")
    parser.add_argument("--out", type=Path, required=True, help="New output directory. Existing directories are rejected.")
    parser.add_argument("--widths", type=int, nargs="+", default=[390, 1280],
                        help="Viewport widths in CSS pixels (default: 390 1280)")
    args = parser.parse_args()
    if not all(1 <= w <= 4096 for w in args.widths):
        parser.error("Each width must be between 1 and 4096 CSS pixels.")
    try:
        report = run(args.html, args.out, args.widths)
    except (OSError, ValueError, Error) as exc:
        sys.exit(f"Inspection stopped. Any generated files have been preserved. {exc}")
    print(report["scope"])
    for view in report["views"]:
        print(view["width"], "px · potential issues", len(view["issues"]), *view["warnings"])
    print(args.out / "report.json")


if __name__ == "__main__":
    main()
