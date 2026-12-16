import json, re, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from tokens import *  # noqa
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

# Usage: python3 brand/tools/build.py <path to the Apple Deckhand repo>
APPLE = Path(sys.argv[1] if len(sys.argv) > 1 else "../Deckhand") / "Deckhand/Assets.xcassets"
OUT = HERE.parent
for d in ["tokens", "logo", "app-icon/android", "icons/svg", "icons/android", "game-symbols", "graphics"]:
    (OUT / d).mkdir(parents=True, exist_ok=True)

def w(path, text):
    p = OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)

# ---------------------------------------------------------------- tokens
def role_table():
    return {r: {"light": resolve(l), "dark": resolve(d), "lightRef": l, "darkRef": d} for r, (l, d) in ROLES.items()}

tokens = {
    "$description": "Deckhand design tokens. Source: tokens.py in the brand kit. Edit there, then regenerate.",
    "palette": PALETTE,
    "roles": role_table(),
    "mark": {k: {"pages": v[0], "needle": v[1]} for k, v in FINISHES.items()},
    "mana": MANA,
    "rarity": RARITY,
    "type": {k: {"size": v[0], "lineHeight": v[1], "weight": v[2], "tracking": v[3], "apple": v[4], "material3": v[5]} for k, v in TYPE.items()},
    "space": SPACE,
    "radius": RADIUS,
    "card": CARD,
    "motionMs": MOTION,
}
w("tokens/deckhand.tokens.json", json.dumps(tokens, indent=2) + "\n")

css = ["/* Deckhand design tokens — generated from tokens.py. Do not edit by hand. */", ":root {"]
for g, steps in PALETTE.items():
    for s, v in steps.items():
        css.append(f"  --dh-{g}-{s}: {v};")
for k, v in MANA.items():
    css.append(f"  --dh-mana-{k.lower()}: {v};")
for k, v in RARITY.items():
    css.append(f"  --dh-rarity-{k}: {v};")
for k, v in SPACE.items():
    css.append(f"  --dh-space-{k}: {v}px;")
for k, v in RADIUS.items():
    css.append(f"  --dh-radius-{k}: {v}px;")
for k, v in MOTION.items():
    css.append(f"  --dh-motion-{k}: {v}ms;")
css.append("  --dh-ease: cubic-bezier(.2, .8, .2, 1);")
css.append('  --dh-font: -apple-system, BlinkMacSystemFont, "SF Pro Text", Roboto, "Inter", "Segoe UI", system-ui, sans-serif;')
for k, v in TYPE.items():
    css.append(f"  --dh-type-{k}: {v[2]} {v[0]}px/{v[1]}px var(--dh-font);")
def kebab(s):
    return re.sub(r"([A-Z])", lambda m: "-" + m.group(1).lower(), s)
css.append("")
css.append("  /* semantic roles, light */")
for r, (l, d) in ROLES.items():
    css.append(f"  --dh-{kebab(r)}: var(--dh-{l.replace('.', '-')});")
css.append("  color-scheme: light dark;")
css.append("}")
css.append("@media (prefers-color-scheme: dark) {\n  :root {")
for r, (l, d) in ROLES.items():
    css.append(f"    --dh-{kebab(r)}: var(--dh-{d.replace('.', '-')});")
css.append("  }\n}")
css.append("/* Force a scheme with data-theme=\"dark\" | \"light\" on <html>. */")
css.append(':root[data-theme="dark"] {')
for r, (l, d) in ROLES.items():
    css.append(f"  --dh-{kebab(r)}: var(--dh-{d.replace('.', '-')});")
css.append("}")
css.append(':root[data-theme="light"] {')
for r, (l, d) in ROLES.items():
    css.append(f"  --dh-{kebab(r)}: var(--dh-{l.replace('.', '-')});")
css.append("}")
css.append("@media (prefers-reduced-motion: reduce) { :root { --dh-motion-fast: 0ms; --dh-motion-base: 0ms; --dh-motion-slow: 0ms; } }")
w("tokens/deckhand-tokens.css", "\n".join(css) + "\n")

def rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]

def swift_color(h):
    r, g, b = rgb(h)
    return f"Color(.sRGB, red: {r:.3f}, green: {g:.3f}, blue: {b:.3f})"

sw = ["// Deckhand design tokens — generated from the brand kit (brand/tokens). Do not edit by hand.",
      "// Semantic roles adapt to light/dark through UIColor/NSColor dynamic providers.", "",
      "import SwiftUI", "#if canImport(UIKit)", "import UIKit", "#else", "import AppKit", "#endif", "",
      "enum DH {"]
sw.append("    enum Palette {")
for g, steps in PALETTE.items():
    for s, v in steps.items():
        sw.append(f"        static let {g}{s} = {swift_color(v)}")
sw.append("    }\n")
sw.append("    private static func dynamic(_ light: String, _ dark: String) -> Color {")
sw.append("        #if canImport(UIKit)")
sw.append("        Color(UIColor { $0.userInterfaceStyle == .dark ? UIColor(hex: dark) : UIColor(hex: light) })")
sw.append("        #else")
sw.append("        Color(NSColor(name: nil) { $0.bestMatch(from: [.darkAqua, .aqua]) == .darkAqua ? NSColor(hex: dark) : NSColor(hex: light) })")
sw.append("        #endif")
sw.append("    }\n")
sw.append("    enum Role {")
for r, (l, d) in ROLES.items():
    sw.append(f'        static let {r} = dynamic("{resolve(l)}", "{resolve(d)}")')
sw.append("    }\n")
sw.append("    enum Mana {")
for k, v in MANA.items():
    sw.append(f"        static let {k.lower()} = {swift_color(v)}")
sw.append("    }\n")
sw.append("    enum Rarity {")
for k, v in RARITY.items():
    sw.append(f"        static let {k} = {swift_color(v)}")
sw.append("    }\n")
sw.append("    enum Space {")
for k, v in SPACE.items():
    sw.append(f"        static let {k}: CGFloat = {v}")
sw.append("    }\n")
sw.append("    enum Radius {")
for k, v in RADIUS.items():
    if k != "full":
        sw.append(f"        static let {k}: CGFloat = {v}")
sw.append("        /// MTG card corner: width × 0.045, continuous.")
sw.append(f"        static func card(width: CGFloat) -> CGFloat {{ width * {CARD['cornerRatio']} }}")
sw.append("    }\n")
sw.append("    enum Motion {")
sw.append("        static let fast = Animation.snappy(duration: 0.15)")
sw.append("        static let base = Animation.smooth(duration: 0.25)")
sw.append("        static let slow = Animation.smooth(duration: 0.4)")
sw.append("    }")
sw.append("}\n")
sw.append("#if canImport(UIKit)\nprivate typealias PlatformColor = UIColor\n#else\nprivate typealias PlatformColor = NSColor\n#endif\n")
sw.append("private extension PlatformColor {")
sw.append("    convenience init(hex: String) {")
sw.append('        let v = UInt64(hex.dropFirst(), radix: 16) ?? 0')
sw.append("        self.init(srgbRed: CGFloat((v >> 16) & 0xFF) / 255, green: CGFloat((v >> 8) & 0xFF) / 255, blue: CGFloat(v & 0xFF) / 255, alpha: 1)")
sw.append("    }")
sw.append("}")
w("tokens/DeckhandTokens.swift", "\n".join(sw) + "\n")

kt = ["// Deckhand design tokens — generated from the brand kit (brand/tokens). Do not edit by hand.",
      "package com.henriksandberg.deckhand.ui.theme", "",
      "import androidx.compose.material3.darkColorScheme",
      "import androidx.compose.material3.lightColorScheme",
      "import androidx.compose.ui.graphics.Color",
      "import androidx.compose.ui.unit.dp", "",
      "object DH {"]
kt.append("    object Palette {")
for g, steps in PALETTE.items():
    for s, v in steps.items():
        kt.append(f"        val {g.capitalize()}{s} = Color(0xFF{v[1:]})")
kt.append("    }\n")
kt.append("    object Mana {")
for k, v in MANA.items():
    kt.append(f"        val {k} = Color(0xFF{v[1:]})")
kt.append("    }\n")
kt.append("    object Rarity {")
for k, v in RARITY.items():
    kt.append(f"        val {k.capitalize()} = Color(0xFF{v[1:]})")
kt.append("    }\n")
kt.append("    object Space {")
for k, v in SPACE.items():
    kt.append(f"        val {k.upper()} = {v}.dp")
kt.append("    }\n")
kt.append("    object Radius {")
for k, v in RADIUS.items():
    if k != "full":
        kt.append(f"        val {k.upper()} = {v}.dp")
kt.append("    }\n")
kt.append("    object MotionMs {")
for k, v in MOTION.items():
    kt.append(f"        const val {k.upper()} = {v}")
kt.append("    }\n")

def c(ref):
    return f"Color(0xFF{resolve(ref)[1:]})"

M3 = {  # Material role -> (light ref, dark ref)
    "primary": ROLES["accent"], "onPrimary": ROLES["onAccent"],
    "primaryContainer": ROLES["accentContainer"], "onPrimaryContainer": ROLES["onAccentContainer"],
    "secondary": ("midnight.600", "midnight.200"), "onSecondary": ("ink.0", "midnight.950"),
    "secondaryContainer": ("midnight.100", "midnight.700"), "onSecondaryContainer": ("midnight.950", "midnight.100"),
    "tertiary": ROLES["signal"], "onTertiary": ("ink.0", "midnight.950"),
    "background": ROLES["background"], "onBackground": ROLES["textPrimary"],
    "surface": ROLES["background"], "onSurface": ROLES["textPrimary"],
    "surfaceContainerLowest": ("ink.0", "ink.950"), "surfaceContainerLow": ("ink.0", "ink.900"),
    "surfaceContainer": ROLES["surface"], "surfaceContainerHigh": ROLES["surfaceRaised"],
    "surfaceContainerHighest": ("ink.200", "ink.700"),
    "surfaceVariant": ROLES["surfaceRaised"], "onSurfaceVariant": ROLES["textSecondary"],
    "outline": ("ink.500", "ink.500"), "outlineVariant": ROLES["border"],
}
kt.append("    /** Brand scheme. Default on every device; Material You dynamic colour is the user's opt-in. */")
kt.append("    val LightScheme = lightColorScheme(")
for k, (l, d) in M3.items():
    kt.append(f"        {k} = {c(l)},")
kt.append("    )\n")
kt.append("    val DarkScheme = darkColorScheme(")
for k, (l, d) in M3.items():
    kt.append(f"        {k} = {c(d)},")
kt.append("    )")
kt.append("}")
w("tokens/DeckhandTokens.kt", "\n".join(kt) + "\n")

# ---------------------------------------------------------------- mark + wordmark
P, N = MARK["pages"], MARK["needle"]

def mark_svg(pages, needle, size=None, box="0 0 100 100"):
    s = f' width="{size}" height="{size}"' if size else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}"{s} role="img" aria-label="Deckhand">'
            f'<path fill="{pages}" d="{P}"/><path fill="{needle}" d="{N}"/></svg>\n')

for name, (pg, nd) in FINISHES.items():
    w(f"logo/deckhand-mark-{name}.svg", mark_svg(pg, nd))
w("logo/deckhand-mark-mono.svg",
  f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Deckhand"><path fill="currentColor" d="{P} {N}"/></svg>\n')

font = TTFont(next(p for p in [Path("/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf"), Path.home() / "Library/Fonts/InterDisplay-SemiBold.otf"] if p.exists()))
gs = font.getGlyphSet()
cmap = font.getBestCmap()
upm = font["head"].unitsPerEm
text = "Deckhand"
x = 0
pen = SVGPathPen(gs)
tracking = -0.02 * upm
kern = {}
for ch in text:
    g = cmap[ord(ch)]
    tp = TransformPen(pen, (1, 0, 0, -1, x, 0))
    gs[g].draw(tp)
    x += gs[g].width + tracking
WORD_D = pen.getCommands()
cap = font["OS/2"].sCapHeight
bp = BoundsPen(gs)
for ch in text:
    pass
WORD_W = x - tracking
# viewBox: baseline at y=0, cap height upwards (negative y)
asc = cap
w("logo/deckhand-wordmark.svg",
  f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {-asc - 20} {WORD_W:.0f} {asc + 40}" role="img" aria-label="Deckhand">'
  f'<path fill="currentColor" d="{WORD_D}"/></svg>\n')

def lockup(pages, needle, ink, bg=None):
    # mark at 100 units tall-ish, wordmark scaled so cap height = 46 units
    sc = 46 / asc
    tx = 124
    wpx = tx + WORD_W * sc + 8
    rect = f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -4 {wpx + 16:.0f} 108" role="img" aria-label="Deckhand">{rect}'
            f'<path fill="{pages}" d="{P}"/><path fill="{needle}" d="{N}"/>'
            f'<path fill="{ink}" transform="translate({tx} 73) scale({sc:.5f})" d="{WORD_D}"/></svg>\n')

w("logo/deckhand-lockup-on-dark.svg", lockup("#45D7D0", "#A6F7ED", "#EEF0F7"))
w("logo/deckhand-lockup-on-light.svg", lockup("#097F8C", "#20BCC5", "#0C102B"))
w("logo/deckhand-lockup-mono.svg", lockup("currentColor", "currentColor", "currentColor"))

# app icon (full-bleed square master; platforms apply their own mask)
def app_icon_svg(pages="#45D7D0", needle="#A6F7ED", size=1024):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="{size}" height="{size}">'
            '<defs><linearGradient id="f" x1="0" y1="0" x2="0" y2="0.7"><stop offset="0" stop-color="#2C3263"/><stop offset="1" stop-color="#0C102B"/></linearGradient>'
            '<radialGradient id="g" cx="0.5" cy="0.38" r="0.5"><stop offset="0" stop-color="#52D9D6" stop-opacity=".22"/><stop offset="1" stop-color="#52D9D6" stop-opacity="0"/></radialGradient></defs>'
            '<rect width="1024" height="1024" fill="url(#f)"/><rect width="1024" height="1024" fill="url(#g)"/>'
            f'<g transform="translate(112 88) scale(8)"><path fill="{pages}" d="{P}"/><path fill="{needle}" d="{N}"/></g></svg>\n')

for name, (pg, nd) in FINISHES.items():
    w(f"app-icon/deckhand-icon-{name}.svg", app_icon_svg(pg, nd))
w("app-icon/favicon.svg",
  '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="#0C102B"/>'
  f'<g transform="translate(13 11) scale(.76)"><path fill="#45D7D0" d="{P}"/><path fill="#A6F7ED" d="{N}"/></g></svg>\n')

# ---------------------------------------------------------------- Android adaptive icon (108dp, 66dp safe circle)
def vd_path(d, fill, extra=""):
    return f'        <path android:fillColor="{fill}" android:pathData="{d}"{extra} />\n'

# mark bbox ~ x 8..92, y 5..94 → fit 62dp tall, centred
S, TX, TY = 0.66, 54 - 50 * 0.66, 54 - 49.5 * 0.66
grp = f'    <group android:scaleX="{S}" android:scaleY="{S}" android:translateX="{TX:.2f}" android:translateY="{TY:.2f}">\n'
head = ('<?xml version="1.0" encoding="utf-8"?>\n<!-- Deckhand mark (binder + compass). Generated from the brand kit. -->\n'
        '<vector xmlns:android="http://schemas.android.com/apk/res/android"\n    android:width="108dp" android:height="108dp"\n'
        '    android:viewportWidth="108" android:viewportHeight="108">\n')
w("app-icon/android/ic_launcher_foreground.xml",
  head + grp + vd_path(P, "#FF45D7D0") + vd_path(N, "#FFA6F7ED") + "    </group>\n</vector>\n")
w("app-icon/android/ic_launcher_monochrome.xml",
  head + grp + vd_path(P + " " + N, "#FF000000") + "    </group>\n</vector>\n")
w("app-icon/android/ic_launcher_background.xml",
  '<?xml version="1.0" encoding="utf-8"?>\n<!-- Midnight field: #2C3263 → #0C102B, same as the Apple icon. -->\n'
  '<vector xmlns:android="http://schemas.android.com/apk/res/android"\n    xmlns:aapt="http://schemas.android.com/aapt"\n'
  '    android:width="108dp" android:height="108dp"\n    android:viewportWidth="108" android:viewportHeight="108">\n'
  '    <path android:pathData="M0,0h108v108h-108z">\n        <aapt:attr name="android:fillColor">\n'
  '            <gradient android:type="linear" android:startX="54" android:startY="0" android:endX="54" android:endY="76"\n'
  '                android:startColor="#FF2C3263" android:endColor="#FF0C102B" />\n        </aapt:attr>\n    </path>\n</vector>\n')
w("app-icon/android/ic_launcher.xml",
  '<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
  '    <background android:drawable="@drawable/ic_launcher_background" />\n    <foreground android:drawable="@drawable/ic_launcher_foreground" />\n'
  '    <monochrome android:drawable="@drawable/ic_launcher_monochrome" />\n</adaptive-icon>\n')

# ---------------------------------------------------------------- feature glyphs
GLYPHS = ["Mark", "Decks", "Library", "Discovery", "Scanner", "Pack", "Sets", "Wishlist", "Trade", "Life", "Nearby"]

def num(s):
    return float(s)

def rect_d(a):
    x, y, wd, ht = (num(a[k]) for k in ("x", "y", "width", "height"))
    r = num(a.get("rx", 0))
    return (f"M{x + r},{y}h{wd - 2 * r}a{r},{r} 0 0 1 {r},{r}v{ht - 2 * r}a{r},{r} 0 0 1 -{r},{r}"
            f"h-{wd - 2 * r}a{r},{r} 0 0 1 -{r},-{r}v-{ht - 2 * r}a{r},{r} 0 0 1 {r},-{r}z")

def circle_d(a):
    cx, cy, r = num(a["cx"]), num(a["cy"]), num(a["r"])
    return f"M{cx - r},{cy}a{r},{r} 0 1 0 {2 * r},0a{r},{r} 0 1 0 -{2 * r},0z"

attr_re = re.compile(r'([\w-]+)="([^"]*)"')
glyph_svgs = {}
for gname in GLYPHS:
    src = (APPLE / f"Deckhand{gname}.imageset" / f"Deckhand{gname}.svg").read_text()
    src = re.sub(r"<metadata>.*?</metadata>", "", src, flags=re.S)
    clean = src.replace('#000', 'currentColor').replace(' width="24" height="24"', "")
    clean = re.sub(r"\n\s*", "", clean).strip() + "\n"
    slug = gname.lower()
    w(f"icons/svg/deckhand-{slug}.svg", clean)
    glyph_svgs[slug] = clean
    # → VectorDrawable (24dp, 100 viewport)
    body = ""
    stroke_ctx = None
    for m in re.finditer(r"<(g|/g|path|rect|circle)\b([^>]*)>", src):
        tag, attrs = m.group(1), dict(attr_re.findall(m.group(2)))
        if tag == "g":
            stroke_ctx = attrs if attrs.get("stroke") else None
            continue
        if tag == "/g":
            stroke_ctx = None
            continue
        d = attrs.get("d") if tag == "path" else rect_d(attrs) if tag == "rect" else circle_d(attrs)
        op = attrs.get("opacity")
        if stroke_ctx:
            alpha = f' android:strokeAlpha="{op}"' if op else ""
            body += (f'    <path android:pathData="{d}" android:strokeColor="#FF000000" android:strokeWidth="{stroke_ctx["stroke-width"]}"'
                     f' android:strokeLineCap="round" android:strokeLineJoin="round"{alpha} />\n')
        else:
            alpha = f' android:fillAlpha="{op}"' if op else ""
            body += f'    <path android:pathData="{d}" android:fillColor="#FF000000"{alpha} />\n'
    w(f"icons/android/ic_deckhand_{slug}.xml",
      '<?xml version="1.0" encoding="utf-8"?>\n<!-- Deckhand glyph, generated from the brand kit. Tint with Icon(tint = …). -->\n'
      '<vector xmlns:android="http://schemas.android.com/apk/res/android"\n    android:width="24dp" android:height="24dp"\n'
      '    android:viewportWidth="100" android:viewportHeight="100">\n' + body + "</vector>\n")

# spark motif
SPARK = "M50 8c3 24 17 38 42 42-25 4-39 18-42 42-3-24-17-38-42-42 25-4 39-18 42-42Z"
w("graphics/deckhand-spark.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><path fill="currentColor" d="{SPARK}"/></svg>\n')

# ---------------------------------------------------------------- mana
mana_svgs = {}
GAME = [p.name[:-9] for p in sorted(APPLE.glob("*.imageset")) if not p.name.startswith(("Deckhand", "AppIcon"))]
for k in GAME:
    src = (APPLE / f"{k}.imageset" / f"{k}.svg").read_text()
    src = re.sub(r"<!--.*?-->", "", src, flags=re.S)
    src = re.sub(r"<metadata>.*?</metadata>", "", src, flags=re.S)
    src = re.sub(r'\s*xmlns:c2pa="[^"]*"', "", src)
    src = re.sub(r'fill="#[0-9a-fA-F]{3,6}"', 'fill="currentColor"', src)
    src = re.sub(r"\n\s*", "", src).replace(' width="32" height="32"', "").strip() + "\n"
    w(f"game-symbols/{k}.svg", src)
    src = src
    mana_svgs[k] = src

json.dump({"word_d": WORD_D, "asc": asc, "word_w": WORD_W}, open(HERE / "wordmark.json", "w"))
print("ok", len(list(OUT.rglob("*"))), "files")
