#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prüft die eingebetteten WOFF-Subsets: Zeichenvorrat und Fonts im Stylesheet.

Aufruf (aus dem Repo-Wurzelverzeichnis):  python3 tools/verify_font.py
"""
import os
import re
import sys

try:
    from fontTools.ttLib import TTFont
except ImportError:
    sys.path.insert(0, os.environ.get("FONTTOOLS_PATH", "/home/user/pylibs"))
    from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = "fonts"

# Kritische Zeichen, die in jedem Subset vorhanden sein müssen
KRITISCH = ("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
            "äöüÄÖÜß„“”‚‘’«»‹›–—·€§©°²½…&@%()+*=!?/\\<>#$_^~|{}[]`';:,.\"-")

fehlend = []


def cmap_zeichensatz(font):
    zeichen = set()
    for tabelle in font["cmap"].tables:
        if tabelle.isUnicode():
            zeichen |= {chr(cp) for cp in tabelle.cmap}
    return zeichen


for name in sorted(os.listdir(os.path.join(ROOT, FONTS))):
    if not name.endswith(".woff"):
        continue
    font = TTFont(os.path.join(ROOT, FONTS, name))
    zeichen = cmap_zeichensatz(font)
    fehlen = [c for c in KRITISCH if c not in zeichen]
    if fehlen:
        fehlend.append((name, fehlen))
    print(f"{name}: {len(zeichen)} gemappte Zeichen")
    for fehl in fehlen:
        print(f"  FEHLT: {fehl!r}")

# Stimmen die Fonts im Stylesheet?
css = open(os.path.join(ROOT, "assets/css/style.css"), encoding="utf-8").read()
faces = re.findall(r'font-family: "([^"]+)";[\s\S]*?font-weight: (\d+);[\s\S]*?src: url\(data:font/woff;base64,', css)
print("Font-Faces im Stylesheet:", faces)
assert faces, "keine @font-face-Blöcke im Stylesheet"

if fehlend:
    print("PRÜFUNG: Fehler, Zeichen fehlen")
    sys.exit(1)
print("PRÜFUNG: Fonts vollständig.")