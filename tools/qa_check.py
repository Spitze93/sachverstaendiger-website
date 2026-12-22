#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""QA-Check für die Website des Sachverständigenbüros Tom Spitzenberg.

Prüft jede Seite auf:
  1. Meta-Description: 151-162 Zeichen, enthält Region
  2. genau eine <h1>
  3. lang="de"
  4. aria-current genau einmal
  5. keine Marketing-Floskeln / Superlative (Wortgrenzen-Matching)
  6. keine Emojis
  7. keine externen Ressourcen (nur tel:, mailto:, data:, relative Pfade)
  8. alle internen Links und Ressourcen existieren

Aufruf:  python3 tools/qa_check.py  (aus dem Wurzelverzeichnis des Repos)
Rückgabe: Exit-Code 0 = alles grün, 1 = Fehler.
"""
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

VERBOTEN = [
    "Premium", "state of the art", "cutting-edge", "Cutting-Edge",
    "innovativ", "revolutionär", "unschlagbar", "Nr\\. 1", "Nummer 1",
    "Top-Adresse", "Ihr Experte", "traumhaft", "Luxus", "Meilenstein",
    "Gamechanger", "Game-Changer", "bahnbrechend", "einzigartig",
]

SEITEN = ["index.html", "baugschaeden-baumaengel/index.html",
          "schimmel-feuchteschaeden/index.html",
          "versicherungsgutachten/index.html", "beweissicherung/index.html",
          "kurzgutachten/index.html", "bauabnahme-uebergabeprotokoll/index.html",
          "hauskauf-modernisierung/index.html", "impressum/index.html",
          "betonschaeden-betoninstandsetzung/index.html",
          "datenschutz/index.html",
          "ueber-mich/index.html"]

fehler = []


def pruefe(seite):
    pfad = os.path.join(ROOT, seite)
    html = open(pfad, encoding="utf-8").read()
    verzeichnis = os.path.dirname(pfad)

    # 1. Meta-Description
    m = re.search(r'<meta name="description" content="([^"]*)">', html)
    if not m:
        fehler.append(f"{seite}: keine Meta-Description")
    else:
        desc = m.group(1)
        if not 151 <= len(desc) <= 162:
            fehler.append(f"{seite}: Meta-Description {len(desc)} Zeichen (Ziel 151-162)")
        if not re.search(r"Eichsfeld|Mühlhausen|Göttingen|Thüringen|Krombach", desc):
            fehler.append(f"{seite}: Meta-Description ohne Region")

    # 2. genau eine h1
    n = len(re.findall(r"<h1[ >]", html))
    if n != 1:
        fehler.append(f"{seite}: {n} <h1> (erwartet 1)")

    # 3. lang=de
    if '<html lang="de">' not in html:
        fehler.append(f"{seite}: kein lang=\"de\"")

    # 4. aria-current genau einmal
    n = html.count('aria-current="page"')
    if n != 1:
        fehler.append(f"{seite}: aria-current {n}x (erwartet 1)")

    # 5. Marketing-Floskeln
    for wort in VERBOTEN:
        if re.search(rf"\b{wort}\b", html, re.I):
            fehler.append(f"{seite}: Verbotswort \"{wort}\"")

    # 6. Emojis (nicht-ASCII, außerhalb bekannter deutscher Sonderzeichen)
    erlaubt = set("äöüßÄÖÜ «»‹›–—’‘“”·€§¼½×✓©°…")
    for ch in html:
        if ord(ch) > 127 and ch not in erlaubt and unicodedata.category(ch).startswith(("So", "Cn", "Co")):
            fehler.append(f"{seite}: Emoji/sonderzeichen U+{ord(ch):04X}")
            break

    # 7. keine externen Ressourcen
    for attr in re.findall(r'(?:href|src)="([^"]*)"', html):
        if attr.startswith(("tel:", "mailto:", "data:", "#")):
            continue
        if re.match(r"https?://|//", attr):
            fehler.append(f"{seite}: externe Ressource {attr}")
            continue
        ziel = re.sub(r"[?#].*$", "", attr)
        if not ziel:
            continue
        absolut = ziel if os.path.isabs(ziel) else os.path.normpath(os.path.join(verzeichnis, ziel))
        # 8. interne Links existieren
        if not os.path.exists(absolut):
            fehler.append(f"{seite}: toter Link {attr}")
        elif attr.endswith("/") and not os.path.isfile(os.path.join(absolut, "index.html")):
            fehler.append(f"{seite}: Ordner ohne index.html {attr}")


for seite in SEITEN:
    pruefe(seite)

if fehler:
    print(f"QA: {len(fehler)} Fehler")
    for f in fehler:
        print("  -", f)
    sys.exit(1)
print(f"QA: {len(SEITEN)} Seiten geprüft, alles grün.")