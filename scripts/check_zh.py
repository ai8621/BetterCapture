#!/usr/bin/env python3
"""Validate the Simplified Chinese string tables. Does not build the Mac app."""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
tables = [
    root / "BetterCapture" / "zh-Hans.lproj" / "Localizable.strings",
    root / "BetterCapture" / "zh-Hans.lproj" / "InfoPlist.strings",
]
entry = re.compile(r'^"(?:\\.|[^"\\])*" = "(?:\\.|[^"\\])*";$')
cjk = re.compile(r"[\u4e00-\u9fff]")
allow_same = {"24 fps", "30 fps", "60 fps"}

def unescape(text):
    out = []
    i = 0
    while i < len(text):
        if text[i] == "\\" and i + 1 < len(text):
            mapping = {"n": "\n", "r": "\r", "t": "\t", "\\": "\\", '"': '"'}
            out.append(mapping.get(text[i + 1], text[i + 1]))
            i += 2
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


failed = False
for path in tables:
    if not path.is_file():
        print("missing", path)
        failed = True
        continue
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line or line.startswith("/*"):
            continue
        if not entry.match(line):
            print(f"{path.name}:{number}: bad syntax")
            failed = True
            continue
        key, value = line.split(" = ", 1)
        value = unescape(value[1:-2])
        key_text = unescape(key[1:-1])
        if key_text in allow_same:
            continue
        if not cjk.search(value):
            print(f"{path.name}:{number}: translation has no Chinese: {key_text}")
            failed = True
if failed:
    sys.exit(1)
print("zh-Hans string tables ok")
