# audius-brand

audius-Markenpaket für opencode (und Claude Code): Tokens, Logo, Schriften und ein fertiges XeLaTeX-Overlay für PDFs.

## Inhalt

```
SKILL.md                    Skill-Beschreibung für opencode / Claude Code
tokens/
  audius.tokens.json        Quelle aller Werte (W3C DTCG)
  gen_tokens.py             erzeugt CSS, Typst, LaTeX und Tailwind-Themes aus dem JSON
  audius-*.css/.typ/.tex    generierte Dateien (nicht von Hand ändern)
pdf/
  audius.tex                XeLaTeX-Overlay (Farben + Schrift + Logo im Kopf)
  audius-brand.tex          Farb-Definitionen für das Overlay
  audius_logo.png           Logo für den Kopf
  fonts/                    Montserrat + Nunito Sans (statische Instanzen, SIL OFL)
assets/
  audius_logo.png           Logo (farbig)
  audius_logo_w.png         Logo (weiß, für dunkle Flächen)
```

## Installation in opencode

```bash
# Skill global installieren (opencode liest ~/.config/opencode/skills/)
mkdir -p ~/.config/opencode/skills/audius-brand
cp -R audius-brand/SKILL.md audius-brand/tokens audius-brand/pdf audius-brand/assets \
      ~/.config/opencode/skills/audius-brand/
```

Alternativ für Claude Code: dasselbe Ziel unter `~/.claude/skills/audius-brand/`. opencode liest diesen Ordner ebenfalls mit.

## PDF mit dem Overlay

Dokument und Overlay müssen im selben Verzeichnis liegen:

```bash
cp -R ~/.config/opencode/skills/audius-brand/pdf/* ./mein-dokument/
cp ~/.config/opencode/skills/audius-brand/assets/audius_logo.png ./mein-dokument/
```

Im Dokument nach der Präambel `\input{audius.tex}` setzen, dann dreimal mit XeLaTeX bauen (`xelatex -interaction=nonstopmode doc.tex`). Die Fonts liegen in `fonts/`, das Logo wird als `audius_logo.png` eingebunden.

Ein Minimal-Beispiel (`pdf/` ist getestet, baut mit XeLaTeX ohne Fehler):

```latex
\documentclass[11pt,a4paper]{article}
\usepackage{fontspec}
\usepackage[table,xcdraw]{xcolor}
\usepackage{titlesec}
\usepackage{graphicx}
\input{audius.tex}
\begin{document}
\headerbrand\par
\section{Titel}
Text mit \textcolor{brandblue}{Navy} und \textcolor{brandcta}{Amber}.
\end{document}
```

## Web-Oberflächen

| Stack | Datei |
|-------|-------|
| Plain CSS | `tokens/audius-tokens.css` |
| Tailwind v4 (`@theme`) | `tokens/audius-tokens.theme.css` |
| `@audiusintelligence/ui` | `tokens/audius-tokens.ui.css` |
| shadcn/ui (HSL) | `tokens/audius-tokens.shadcn.css` |

## Marke ändern

```bash
cd tokens
# audius.tokens.json editieren, dann:
python3 gen_tokens.py audius.tokens.json
```

Der Generator schreibt seine Dateien ins aktuelle Verzeichnis. Die Ausgabe ist reproduzierbar (beim Paketbau gegen die Originaldateien geprüft).

## Hinweise

- **Logo und Marke** gehören audius. Nutzung bitte nur im Rahmen der internen Richtlinien bzw. nach Absprache.
- **Schriften** Montserrat und Nunito Sans stehen unter der SIL Open Font License. Die Lizenz liegt bei Google Fonts. Interstate ist **nicht** enthalten, weil sie kommerziell lizenziert ist.
- Nicht enthalten: der Skill `audius-ui` (benötigt Zugriff auf das interne GitHub-Packages-Paket `@audiusintelligence/ui`).
- Geprüft: Token-Generierung reproduziert alle Ausgaben byte-genau; PDF-Overlay baut mit XeLaTeX und zeigt Logo, Schriften und Farben korrekt.
