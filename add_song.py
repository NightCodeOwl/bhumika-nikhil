import re

for page, src in {
    "index.html": "song.mp3",
    "bride/index.html": "../song.mp3",
    "groom/index.html": "../song.mp3",
}.items():
    html = open(page, encoding="utf-8").read()
    html, n = re.subn(r'(<audio id="au"[^>]*?src=")[^"]*"',
                      lambda m: m[1] + src + '"', html)
    assert n == 1, page
    open(page, "w", encoding="utf-8").write(html)