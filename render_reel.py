"""Render an animated reel: render_reel.py <html> <out.mp4> <seconds> [frames-to-preview as t,t,...]"""
import sys, subprocess, pathlib, os
from playwright.sync_api import sync_playwright

base = pathlib.Path(__file__).parent.resolve()
html, out, dur = sys.argv[1], sys.argv[2], float(sys.argv[3])
preview = [float(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else None
fps = 30
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto((base / html).as_uri()); pg.wait_for_timeout(800)
    if preview:
        for t in preview:
            pg.evaluate(f"render({t})")
            pg.screenshot(path=str(base / f"preview_{t}.jpg"), type="jpeg", quality=80)
        sys.exit(0)
    tmp = str(base / (out + ".tmp.mp4"))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg", "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp],
                          stdin=subprocess.PIPE)
    for i in range(int(dur * fps)):
        pg.evaluate(f"render({i / fps})")
        ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
    ff.stdin.close()
    if ff.wait() == 0:
        os.replace(tmp, str(base / out)); print("ok", out)
    b.close()
