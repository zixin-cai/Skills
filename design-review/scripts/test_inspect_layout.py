"""Run with python3.13 -B test_inspect_layout.py NEW_EVIDENCE_DIRECTORY."""
import json
import struct
import subprocess
import sys
from pathlib import Path


def check(folder, name, html):
    source = folder / (name + ".html")
    source.write_text(html, encoding="utf-8")
    out = folder / name
    command = [sys.executable, "-B", str(Path(__file__).with_name("inspect_layout.py")),
               str(source), "--out", str(out), "--widths", "360", "900"]
    subprocess.run(command, check=True)
    report = out / "report.json"
    original = report.read_bytes()
    repeat = subprocess.run(command, capture_output=True)
    assert repeat.returncode and report.read_bytes() == original
    assert source.read_text(encoding="utf-8") == html
    views = json.loads(original)["views"]
    for view, width in zip(views, (360, 900), strict=True):
        image = (out / view["screenshot"]).read_bytes()
        assert struct.unpack(">II", image[16:24]) == (width, view["captureHeight"])
        assert view["width"] == width
    return views


def main(folder):
    folder.mkdir(exist_ok=False)
    good = check(folder, "good", """<!doctype html><style>body{color:#152338;background:white}
        h1{font: bold 30px sans-serif;color:#888}</style><h1>正确标题</h1><p>内容</p>""")
    assert all(v["estimated"] == 2 and not v["issues"] for v in good)
    narrow, wide = check(folder, "bad", """<!doctype html><style>
        p{width:500px;color:#aaa} div{width:50px;overflow:hidden;white-space:nowrap}
        section{height:20px;overflow:hidden;line-height:20px}</style>
        <p>对比度过低</p><div><span>窄栏中被截断的行</span></div>
        <section>第一行<br>第二行</section>""")
    assert {'horizontal_scroll','outside_viewport','text_clip','contrast'} == {i["kind"] for i in narrow["issues"]}
    assert sorted(i["kind"] for i in wide["issues"]) == ["contrast", "text_clip", "text_clip"]
    blank = check(folder, "blank", """<!doctype html>
        <meta http-equiv="refresh" content="0;url=https://escape.invalid/">
        <style>@import 'https://blocked.invalid/style.css';</style>
        <img src="https://blocked.invalid/x" onerror="document.body.innerText='event'">
        <script>document.body.innerText='executed'</script>""")
    assert all(not v["textRuns"] and v["scripts"] and v["warnings"] for v in blank)
    assert all(v["policyBlocks"] >= 2 for v in blank)
    print("Verified", folder)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
