---
name: audius-brand
description: audius SE Markenidentität (Farben, Schriften, Logo) für PDFs, Dokumente und Web-Oberflächen. Nutzen bei "audius Brand", "audius Farben", "audius-Design", "in audius-Corporate-Design", "PDF im audius-Look", "audius-Tokens" oder wenn ein Dokument/eine UI für audius entsteht. Liefert die Tokens (DTCG-JSON + generierte CSS/Typst/LaTeX-Dateien) und ein fertiges XeLaTeX-Overlay.
---

# audius-brand — audius SE Corporate Identity

Single Source of Truth für die audius-Marke: `tokens/audius.tokens.json` (W3C DTCG).
Daraus generiert `tokens/gen_tokens.py` CSS, Typst, LaTeX und Tailwind-Themes.

## Regeln

1. **Keine Markenfarben erfinden.** Nur Werte aus `tokens/audius.tokens.json` (oder den generierten Dateien) verwenden. Fehlt ein Wert: nachfragen, nicht raten.
2. **Marke ändern = JSON editieren, dann generieren:**
   `cd tokens && python3 gen_tokens.py audius.tokens.json`
   Nie die generierten Dateien von Hand editieren.
3. **Schriften:** Headings/Buttons/Zahlen = Montserrat, Fließtext/UI = Nunito Sans.
4. **Logo:** `assets/audius_logo.png` (farbig) bzw. `audius_logo_w.png` (weiß, für dunkle Flächen). Nur unverändert verwenden, nicht verzerren oder einfärben.

## Was wohin

| Ziel | Datei |
|------|-------|
| Quelle aller Werte | `tokens/audius.tokens.json` |
| PDF / LaTeX (Farben) | `tokens/audius-brand.tex` |
| PDF / Typst | `tokens/audius-tokens.typ` |
| Web: Plain CSS-Variablen | `tokens/audius-tokens.css` |
| Web: Tailwind v4 `@theme` | `tokens/audius-tokens.theme.css` |
| Web: `@audiusintelligence/ui` | `tokens/audius-tokens.ui.css` |
| Web: shadcn/ui (HSL, Light) | `tokens/audius-tokens.shadcn.css` |
| Fertiges XeLaTeX-Overlay | `pdf/audius.tex` (+ `pdf/fonts/`, `pdf/audius_logo.png`) |

## PDF erstellen

Die PDF-Regeln (XeLaTeX, drei Läufe, PNG-Sichtprüfung) stehen in der globalen corporate-pdf-Regelsammlung, falls vorhanden (`~/.config/corporate-pdf/RULES.md`). Ohne diese Sammlung gilt:

1. Dokument und das Overlay-Set in **dasselbe** Verzeichnis kopieren: `pdf/*`, `pdf/fonts/`, `pdf/audius_logo.png`.
2. Im Dokument nach der Präambel `\input{audius.tex}` setzen.
3. Mit XeLaTeX bauen, dreimal laufen lassen (Inhaltsverzeichnis, LastPage).
4. Ergebnis als PNG rendern (`pdftoppm -png`) und ansehen. Nicht gesehen = nicht fertig.

## Web-UI

- Plain Web: `tokens/audius-tokens.css` einbinden, dann `var(--navy)`, `var(--amber)` usw.
- Tailwind v4: `tokens/audius-tokens.theme.css` in die `@import`-Kette, dann Klassen wie `bg-navy`, `text-ink`, `bg-amber`.
- Schriften über Google Fonts laden: Montserrat, Nunito Sans.

## Farb-Kurzreferenz

| Token | Hex | Verwendung |
|-------|-----|-----------|
| navy | `#163F62` | Primär: Headings, Struktur, Buttons, Tabellenkopf |
| navy-dark | `#11314C` | Hover, Cover-Verlauf, Footer |
| sky | `#7CC4E7` | Akzent, Linien, Info |
| amber | `#F59C00` | CTA, Hervorhebung (Zahlen, Tore) |
| crimson | `#A02033` | Warnung |
| ink | `#263238` | Fließtext |
| text-secondary | `#546E7A` | Sekundärtext |
| muted | `#90A4AE` | Captions, Fußzeile |
| cloud | `#ECEFF1` | Flächen, Kartenhintergrund |
| gray-200 | `#E8E8ED` | Haarlinien, Rahmen |

Vollständige Liste (inkl. Grauskala, Semantikfarben, Maße): `tokens/audius.tokens.json`.
