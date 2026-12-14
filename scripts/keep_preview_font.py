#!/usr/bin/env python3
"""Keep the Korean font for link preview images in docs.json.

Mintlify's default font has no Hangul, so previews render as boxes without it.
2026-10-29: a web editor publish (92e9203) silently removed this setting.

  keep_preview_font.py           restore the setting if missing
  keep_preview_font.py --check   exit 1 if missing, change nothing
"""
import json
import sys

path = next((a for a in sys.argv[1:] if not a.startswith("--")), "docs.json")
with open(path, encoding="utf-8") as f:
    config = json.load(f)

if ((config.get("thumbnails") or {}).get("fonts") or {}).get("family"):
    print("preview font: ok")
    sys.exit(0)

if "--check" in sys.argv:
    print("preview font: MISSING in " + path)
    sys.exit(1)

thumbnails = config["thumbnails"] = config.get("thumbnails") or {}
thumbnails.setdefault("appearance", "dark")  # part of the block that was removed
thumbnails["fonts"] = thumbnails.get("fonts") or {}
thumbnails["fonts"]["family"] = "Noto Sans KR"
with open(path, "w", encoding="utf-8") as f:
    f.write(json.dumps(config, indent=2, ensure_ascii=False) + "\n")
print("preview font: restored")
