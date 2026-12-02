"""Rebuild ../public/index.html from menu-template.html and the images in ./assets.

Edit menu-template.html (dishes, prices and English translations are in the
<script> near the bottom: the S array, the T object and the EN dictionary),
then run:   python build.py
The result is one self-contained file with every photo and font embedded.
"""
import base64
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ASSETS = HERE / "assets"
OUT = HERE.parent / "public" / "index.html"


def b64(name: str) -> str:
    return base64.b64encode((ASSETS / name).read_bytes()).decode()


html = (HERE / "menu-template.html").read_text(encoding="utf-8")
files = {"__ANTON__": "anton.woff2", "__LOGO__": "logo-640.webp", "__STORE__": "p_store.webp"}
for key in ["sandwich", "bucket", "tacos", "chicken", "burger", "texmex", "fries", "can"]:
    files[f"__P_{key.upper()}__"] = f"p_{key}.webp"
for placeholder, filename in files.items():
    html = html.replace(placeholder, b64(filename))

left = sorted(set(re.findall(r"__[A-Z_]+__", html)))
if left:
    raise SystemExit(f"Placeholders without an image: {left}")

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, encoding="utf-8")
print(f"Wrote {OUT} ({OUT.stat().st_size // 1024} KB)")
