#!/usr/bin/env python3
"""Keep the Korean font for link preview images in docs.json.

Mintlify's default font has no Hangul, so previews render as boxes without it.
2026-10-29: a web editor publish (92e9203) silently removed this setting.

2026-12-14: any other font counts as broken too, a picked Latin font renders boxes
just the same. To change the font on purpose, change FAMILY here.

  keep_preview_font.py           set the font if it is missing or different
  keep_preview_font.py --check   exit 1 in that case, change nothing
"""
import json
import sys

FAMILY = "Noto Sans KR"
path = next((a for a in sys.argv[1:] if not a.startswith("--")), "docs.json")
with open(path, encoding="utf-8") as f:
    config = json.load(f)

fonts = (config.get("thumbnails") or {}).get("fonts") or {}
# A "source" file wins over the family name in Mintlify, so it must be gone too.
if fonts.get("family") == FAMILY and not fonts.get("source"):
    print("preview font: ok")
    sys.exit(0)

if "--check" in sys.argv:
    print("preview font: MISSING or changed in " + path)
    sys.exit(1)

thumbnails = config["thumbnails"] = config.get("thumbnails") or {}
thumbnails.setdefault("appearance", "dark")  # part of the block that was removed
thumbnails["fonts"] = {"family": FAMILY}
with open(path, "w", encoding="utf-8") as f:
    f.write(json.dumps(config, indent=2, ensure_ascii=False) + "\n")
print("preview font: restored")
