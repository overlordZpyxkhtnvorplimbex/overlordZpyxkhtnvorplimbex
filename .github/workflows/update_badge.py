import os, re, urllib.parse

track = os.environ["TRACK"]
label = urllib.parse.quote(track)
badge = (
    '<img src="https://img.shields.io/badge/сейчас_слушаю-'
    + label
    + '-b39ddb?labelColor=455a64&color=b39ddb" '
    'alt="Сейчас слушаю"/>'
)

pattern = re.compile(
    r'(<!-- NOWPLAYING_START -->).*?(<!-- NOWPLAYING_END -->)',
    re.DOTALL,
)

with open("README.md", "r", encoding="utf-8") as f:
    content = f.read()

content, n = pattern.subn(lambda m: m.group(1) + "\n  " + badge + "\n  " + m.group(2), content)
if n == 0:
    raise SystemExit("NOWPLAYING markers not found in README.md")

with open("README.md", "w", encoding="utf-8") as f:
    f.write(content)
