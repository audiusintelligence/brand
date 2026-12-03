#!/usr/bin/env python3
"""audius.tokens.json (DTCG) -> Typst + CSS + LaTeX. Single source, drei Engines."""
import json, sys, pathlib

src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "audius.tokens.json")
data = json.loads(src.read_text())

def leaves(node, prefix=()):
    for k, v in node.items():
        if k.startswith("$"):
            continue
        if isinstance(v, dict) and "$value" in v:
            yield prefix + (k,), v["$value"], v.get("$type")
        elif isinstance(v, dict):
            yield from leaves(v, prefix + (k,))

toks = list(leaves(data))
# Farben ohne Gruppen-Präfix (navy statt color-navy) — matcht bestehendes .tex/CSS.
def short(parts): return parts[1:] if parts[0] == "color" else parts

# ---- Typst (Bezeichner: keine Bindestriche) ----
typ = ["// AUTO-GENERATED aus audius.tokens.json — nicht von Hand editieren.\n"]
for parts, val, typ_ in toks:
    ident = "_".join(short(parts)).replace("-", "_")
    if typ_ == "color":
        typ.append(f'#let {ident} = rgb("{val}")')
    elif typ_ == "fontFamily":
        typ.append(f'#let {ident} = "{val}"')
    else:  # dimension
        typ.append(f'#let {ident} = {val}')
pathlib.Path("audius-tokens.typ").write_text("\n".join(typ) + "\n")

# ---- CSS custom properties ----
css = [":root{"]
for parts, val, _ in toks:
    css.append(f'  --{"-".join(short(parts))}: {val};')
css.append("}")
pathlib.Path("audius-tokens.css").write_text("\n".join(css) + "\n")

# ---- LaTeX bare names (navy/amber) — für hand-gesetzte Decks ----
tex = ["% AUTO-GENERATED aus audius.tokens.json"]
for parts, val, typ_ in toks:
    if typ_ == "color":
        cname = "".join(short(parts)).replace("-", "")
        tex.append(f"\\definecolor{{{cname}}}{{HTML}}{{{val.lstrip('#')}}}")
    elif typ_ == "fontFamily":
        tex.append(f'% font {"-".join(parts)} = {val}')
pathlib.Path("audius-tokens.tex").write_text("\n".join(tex) + "\n")

# ---- LaTeX brand* aliases — für das corporate-pdf-Overlay (Loop-Schluss) ----
# Mappt semantische Tokens auf die brand*-Namen, die template.tex erwartet.
LATEX_ALIAS = {
    "navy": "brandblue", "sky": "brandcyan", "amber": "brandcta",
    "navy-dark": "brandink", "cloud": "brandbg", "hair": "brandborder",
    "muted": "brandmuted", "ink": "brandbodytext",
}
brand = ["% AUTO-GENERATED aus audius.tokens.json — via \\input im Overlay einbinden."]
for parts, val, typ_ in toks:
    if typ_ == "color":
        key = "-".join(short(parts))
        if key in LATEX_ALIAS:
            brand.append(f"\\definecolor{{{LATEX_ALIAS[key]}}}{{HTML}}{{{val.lstrip('#')}}}")
pathlib.Path("audius-brand.tex").write_text("\n".join(brand) + "\n")

# ---- Web: Tailwind-v4 @theme (Web-Namen audius-* / apple-gray-* / apple-blue) ----
# Mappt die SSOT-Farb-Keys auf die Web-CSS-Variablennamen (Loop-Schluss fürs Frontend).
WEB_ALIAS = {
    "navy": "audius-navy", "navy-dark": "audius-navy-dark", "navy-light": "audius-navy-light",
    "steel": "audius-steel", "sky": "audius-sky", "amber": "audius-amber", "crimson": "audius-crimson",
    "ice": "audius-ice", "soft-sky": "audius-soft-sky", "soft-amber": "audius-soft-amber",
    "cloud": "audius-light", "apple-blue": "apple-blue",
    "ink": "audius-text", "text-secondary": "audius-text-secondary", "muted": "audius-text-muted",
    "gray-50": "apple-gray-50", "gray-100": "apple-gray-100", "gray-200": "apple-gray-200",
    "gray-300": "apple-gray-300", "gray-400": "apple-gray-400", "gray-500": "apple-gray-500",
    "gray-600": "apple-gray-600", "gray-700": "apple-gray-700", "gray-800": "apple-gray-800",
    "gray-900": "apple-gray-900", "success": "success", "warning": "warning", "error": "error",
}
theme = ["/* AUTO-GENERATED aus audius.tokens.json — nicht von Hand editieren.", "   Regenerieren: python3 gen_tokens.py audius.tokens.json */", "@theme {"]
for parts, val, typ_ in toks:  # Fonts
    if typ_ == "fontFamily":
        theme.append(f'  --font-{"sans" if parts[-1] == "body" else "heading"}: "{val}", system-ui, sans-serif;')
for parts, val, typ_ in toks:  # Farben (Web-Namen)
    if typ_ == "color":
        key = "-".join(short(parts))
        if key in WEB_ALIAS:
            theme.append(f"  --color-{WEB_ALIAS[key]}: {val};")
for parts, val, typ_ in toks:  # radius.pill
    if typ_ == "dimension" and short(parts) == ("radius", "pill"):
        theme.append(f"  --radius-pill: {val};")
theme.append("}")
pathlib.Path("audius-tokens.theme.css").write_text("\n".join(theme) + "\n")

# ---- Web: shadcn/ui :root HSL (Light) — für die Admin-App (Radix/shadcn) ----
def hex_to_hsl(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    mx, mn = max(r, g, b), min(r, g, b)
    l, d = (mx + mn) / 2, mx - mn
    if d == 0:
        hh = s = 0.0
    else:
        s = d / (1 - abs(2 * l - 1))
        hh = (((g - b) / d) % 6 if mx == r else (b - r) / d + 2 if mx == g else (r - g) / d + 4) * 60
    return f"{hh:.0f} {s * 100:.0f}% {l * 100:.0f}%"

SHADCN = {  # shadcn-Rolle -> SSOT-Farb-Key (semantisches Mapping)
    "background": "white", "foreground": "ink", "card": "white", "card-foreground": "ink",
    "popover": "white", "popover-foreground": "ink", "primary": "navy", "primary-foreground": "white",
    "secondary": "gray-100", "secondary-foreground": "navy", "muted": "gray-100", "muted-foreground": "text-secondary",
    "accent": "ice", "accent-foreground": "navy", "destructive": "error", "destructive-foreground": "white",
    "border": "gray-200", "input": "gray-200", "ring": "navy",
}
cmap = {"-".join(short(p)): v for p, v, t in toks if t == "color"}
sh = ["/* AUTO-GENERATED aus audius.tokens.json — shadcn/ui :root (Light). Dark-Variante separat. */", ":root {"]
for role, key in SHADCN.items():
    sh.append(f"  --{role}: {hex_to_hsl(cmap[key])};")
sh.append("  --radius: 0.5rem;")
sh.append("}")
pathlib.Path("audius-tokens.shadcn.css").write_text("\n".join(sh) + "\n")

# ---- Web: @audiusintelligence/ui @theme (Clever-Apps: bare Namensraum navy/amber + Surfaces) ----
UI_ALIAS = {
    "navy": "navy", "steel": "steel", "amber": "amber", "ice": "ice", "sky": "sky", "crimson": "crimson",
    "ink": "text", "text-secondary": "text-secondary", "muted": "text-muted", "apple-blue": "apple-blue",
    "cloud": "card", "light": "light", "border": "border",
    "gray-50": "apple-gray-50", "gray-100": "apple-gray-100", "gray-200": "apple-gray-200",
    "gray-300": "apple-gray-300", "gray-400": "apple-gray-400", "gray-500": "apple-gray-500",
    "gray-600": "apple-gray-600", "gray-700": "apple-gray-700", "gray-800": "apple-gray-800", "gray-900": "apple-gray-900",
    "success": "success", "warning": "warning", "error": "error",
}
ui = ["/* AUTO-GENERATED aus audius.tokens.json — @audiusintelligence/ui @theme (Clever-Apps). */", "@theme {"]
for parts, val, typ_ in toks:
    if typ_ == "fontFamily":
        ui.append(f'  --font-{"sans" if parts[-1] == "body" else "heading"}: "{val}", system-ui, sans-serif;')
for parts, val, typ_ in toks:
    if typ_ == "color":
        key = "-".join(short(parts))
        if key in UI_ALIAS:
            ui.append(f"  --color-{UI_ALIAS[key]}: {val};")
ui.append(f"  --color-info: {cmap['apple-blue']};")   # Interaktion/Links = apple-blue
ui.append(f"  --color-primary: {cmap['navy']};")       # Marken-Entscheidung: Primary = navy
for parts, val, typ_ in toks:
    if typ_ == "dimension" and short(parts) == ("radius", "pill"):
        ui.append(f"  --radius-pill: {val};")
ui.append("}")
pathlib.Path("audius-tokens.ui.css").write_text("\n".join(ui) + "\n")

print(f"{len(toks)} Tokens -> PDF(typ,css,tex,brand) + Web(theme.css=Console, shadcn.css=Admin, ui.css=Clever)")
