#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Erzeugt WOFF1-Subsets der Schriftarten für die Website.

Quellen: gebundelte TTFs des presentation-builder-Laufzeitsystems.
Zeichensatz: alle auf der Website vorkommenden Zeichen plus Reserve.

Aufruf (aus dem Repo-Wurzelverzeichnis):
    python3 tools/subset_font.py

Erzeugt fonts/*.woff und gibt die Base64-Blöcke für style.css aus
(siehe tools/embed_fonts.txt im Build-Verzeichnis).
"""
import base64
import os
import sys

try:
    from fontTools import subset
except ImportError:
    sys.path.insert(0, os.environ.get("FONTTOOLS_PATH", "/home/user/pylibs"))
    from fontTools import subset

BUNDLED = "/home/user/skills/presentation-builder/runtime/library/.bundled"

FONTS = {
    "archivo-bold": ("Archivo-Bold-951a0eba.ttf", "Archivo", 700),
    "lato-regular": ("Lato-Regular-7ae714b6.ttf", "Lato", 400),
    "lato-bold": ("Lato-Bold-14f7de6b.ttf", "Lato", 700),
}

# Zeichensatz: sichtbares ASCII, Deutsch, Typografie
CHARSET = set(chr(c) for c in range(0x20, 0x7F))
CHARSET |= set("äöüÄÖÜß€§©°²³¼½×‰µ")
CHARSET |= set("„“”‚‘’«»‹›–—·…†‡№")
#Alle Zeichen aus den HTML-Dateien dazu (sicherheitshalber)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for dirpath, _dirs, fnames in os.walk(ROOT):
    if "fonts" in dirpath or "tools" in dirpath:
        continue
    for fn in fnames:
        if fn.endswith((".html", ".md", ".txt")):
            with open(os.path.join(dirpath, fn), encoding="utf-8") as f:
                CHARSET |= set(f.read())
CHARSET.discard("\n"); CHARSET.discard("\t"); CHARSET.discard("\r")


def subsetze(name, datei):
    quelle = os.path.join(BUNDLED, datei)
    options = subset.Options()
    options.flavor = "woff"
    options.layout_features = ["kern", "liga", "ccmp"]
    options.name_IDs = [1, 2]
    options.hinting = True
    font = subset.load_font(quelle, options)
    subsetter = subset.Subsetter(options)
    subsetter.populate(text="".join(sorted(CHARSET)))
    subsetter.subset(font)
    ziel = os.path.join(ROOT, "fonts", name + ".woff")
    os.makedirs(os.path.dirname(ziel), exist_ok=True)
    subset.save_font(font, ziel, options)
    return ziel


if __name__ == "__main__":
    print(f"Zeichensatz: {len(CHARSET)} Zeichen")
    for name, (datei, familie, gewicht) in FONTS.items():
        ziel = subsetze(name, datei)
        groesse = os.path.getsize(ziel)
        b64 = base64.b64encode(open(ziel, "rb").read()).decode()
        print(f"{name}: {groesse} Bytes WOFF, {len(b64)} Zeichen Base64")
