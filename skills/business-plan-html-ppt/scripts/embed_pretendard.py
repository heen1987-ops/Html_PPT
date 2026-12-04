"""Embed the bundled Pretendard font in a standalone HTML slide deck."""
from argparse import ArgumentParser
from base64 import b64encode
from html import escape
from pathlib import Path
import re

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FONT_URL = re.compile(r'url\(\s*["\']?\.\./assets/PretendardVariable\.woff2["\']?\s*\)')

def embed(source):
    font = (ASSETS / "PretendardVariable.woff2").read_bytes()
    if not font.startswith(b"wOF2"):
        raise ValueError("Bundled Pretendard must be WOFF2")
    encoded = b64encode(font).decode("ascii")
    updated, matches = FONT_URL.subn(f'url("data:font/woff2;base64,{encoded}")', source)
    if not matches:
        raise ValueError("Missing the bundled Pretendard font-face URL")
    license_text = (ASSETS / "Pretendard-OFL.txt").read_text(encoding="utf-8-sig")
    notice = f'<template id="pretendard-license">{escape(license_text)}</template>\n'
    updated, matches = re.subn(r"</body\s*>", lambda match: notice + match[0], updated, count=1, flags=re.I)
    if not matches:
        raise ValueError("Missing HTML body closing tag")
    return updated

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    updated = embed(args.source.read_text(encoding="utf-8-sig"))
    args.output.write_text(updated, encoding="utf-8")

if __name__ == "__main__":
    main()

