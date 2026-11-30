import json, sys, urllib.parse, pathlib
from playwright.sync_api import sync_playwright

base = pathlib.Path(__file__).parent.resolve()
posts = json.loads((base / sys.argv[1]).read_text())
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for post in posts:
        url = (base / "template.html").as_uri() + "?p=" + post["id"] + "#" + urllib.parse.quote(json.dumps(post["design"]))
        pg.goto(url); pg.wait_for_timeout(600)
        pg.screenshot(path=str(base / "posts" / f"{post['id']}.png"))
        print("rendered", post["id"])
    b.close()
