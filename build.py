#!/usr/bin/env python3
"""Build index.html from src/index.template.html + config.json.
Edit config.json (brand name, email, booking link, demo links), then run: python3 build.py"""
import json, pathlib
root = pathlib.Path(__file__).parent
cfg = json.loads((root/"config.json").read_text())
html = (root/"src/index.template.html").read_text()
for k, v in cfg.items():
    html = html.replace("{{%s}}" % k, v)
assert "{{" not in html, "unreplaced placeholder"
(root/"index.html").write_text(html)
print("built index.html with brand:", cfg["BRAND"])
