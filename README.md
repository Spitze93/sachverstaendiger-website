# Sachverständigenbüro Tom Spitzenberg – Website

Statische Website mit 10 Seiten: Startseite, sieben Leistungsseiten, Impressum und Datenschutz.
Kein CMS, keine Cookies, kein Tracking, keine externen Abhängigkeiten. Die Schriften
(Archivo für Überschriften, Lato für Text) sind als WOFF1-Subsets (Base64) direkt im
Stylesheet eingebettet.

## Struktur

```
index.html                      Startseite (Leistungen, Kurzprofil, Kontakt)
baugschaeden-baumaengel/        Bauschäden & Baumängel
schimmel-feuchteschaeden/       Schimmel- & Feuchteschäden
versicherungsgutachten/         Versicherungsgutachten
beweissicherung/                Beweissicherung (DIN 4123)
kurzgutachten/                  Kurzgutachten & Prüfung von Gutachten
bauabnahme-uebergabeprotokoll/  Bauabnahme & Übergabeprotokoll
hauskauf-modernisierung/        Hauskaufberatung & Modernisierungscheck
impressum/                      Impressum
datenschutz/                    Datenschutzerklärung
assets/css/style.css            Design-System (Farben, Typografie, Layouts)
tools/qa_check.py               QA-Skript (Meta-Descriptions, h1, Links, Floskel-Check)
tools/subset_font.py            Schriften subsetting (WOFF1)
tools/verify_font.py            Font-Subsets prüfen
robots.txt                      Crawler-Hinweis
```

Alle Links sind relativ; die Seiten laufen deshalb überall, auch in Unterverzeichnissen.

## Hosting auf GitHub Pages

1. Repo bleibt öffentlich (kostenloser Plan).
2. In den Repository-Einstellungen unter **Settings → Pages** als Source
   **Deploy from a branch** wählen: Branch `main`, Ordner `/ (root)`.
3. Die Website liegt dann unter
   `https://spitze93.github.io/sachverstaendiger-website/`.

## Eigene Domain (optional)

1. Domain per A/CNAME auf GitHub Pages zeigen lassen, in **Settings → Pages → Custom domain**
   eintragen, z. B. `gutachten-spitzenberg.de`.
2. HTTPS erzwingen (Haken bei **Enforce HTTPS**).

## Anpassen

- **Texte:** jeweils in der `index.html` des Seitenordners; Kontaktdaten zusätzlich im
  Footer jeder Seite und im Impressum.
- **Farben:** Variablen am Anfang von `assets/css/style.css` (`--ink`, `--blue`, `--shade`).
- **Neue Leistungsseite:** Ordner anlegen, `index.html` nach dem Muster einer bestehenden
  Leistungsseite aufbauen, danach Links in Hauptnavigation (alle Seiten) und Footer
  ergänzen.

## Qualitätssicherung

Vor jedem Push aus dem Repo-Wurzelverzeichnis:

```bash
python3 tools/qa_check.py
```

Das Skript prüft Meta-Descriptions (151–162 Zeichen, mit Region), genau eine `h1` je Seite,
`lang="de"`, genau ein `aria-current="page"` je Seite, Marketing-Floskeln, Emojis, externe
Ressourcen und tote Links.

