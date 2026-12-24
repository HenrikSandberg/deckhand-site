# Deckhand brand kit

The shared design profile for Deckhand on Apple platforms, Android and this website.
Open `brand/index.html` (served at `/brand/`) for the visual guide.

## One identity

- **Midnight** (`#2C3263` → `#0C102B`) is the field. **Aether** (`#52D9D6` on dark, `#097F8C` on light) is light and action. **Ember** (`#F0A04B`) is the single warm signal.
- The mark is the open binder with a compass needle for a spine. Four finishes (aether, common, rare, mythic) match the Apple icon variants and the rarity colours.
- Every Deckhand glyph: 100-unit grid, 5.5 stroke, round caps and joins, secondary strokes at 62 % opacity, and one solid four-point spark.
- The UI stays quiet so card art carries the colour. Mana and rarity colours describe card content only.

## Platform dialects

| | Apple | Android | Web |
|---|---|---|---|
| Chrome | Liquid Glass for navigation, toolbars, floating actions, sheets | Material 3 Expressive, edge-to-edge | Frosted sticky nav |
| Colour | `DH.Role.*` from `DeckhandTokens.swift` | `DH.LightScheme` / `DH.DarkScheme`; Material You as opt-in | `--dh-*` from `deckhand-tokens.css` |
| Type | SF Pro, Dynamic Type | Roboto / Roboto Flex, scalable sp | System stack |
| Generic icons | SF Symbols | Material Symbols Rounded | Material Symbols Rounded |
| App icon | Icon Composer layers (`Deckhand Icon*.icon`) | `app-icon/android/` adaptive + monochrome | `app-icon/favicon.svg` |

## Folders

| Folder | Contents |
|---|---|
| `tokens/` | `deckhand.tokens.json`, `deckhand-tokens.css`, `DeckhandTokens.swift`, `DeckhandTokens.kt` |
| `logo/` | Mark in four finishes + mono, wordmark (outlined Inter Display SemiBold), lockups; PNGs in `logo/png/` |
| `app-icon/` | Full-bleed square masters (platforms apply their own mask), favicon, Android adaptive icon XML |
| `icons/` | Eleven Deckhand glyphs as SVG (`currentColor`), PNG (96 px, white/midnight/aether) and Android VectorDrawable |
| `game-symbols/` | Mana and game symbols drawn from scratch for Deckhand (`Tools/build_game_symbols.py` in the Apple repo). The symbols they depict belong to Wizards of the Coast |
| `graphics/` | Spark motif, atmosphere backgrounds, 1200×630 share image |
| `tutor/` | Tutor (AI deckbuilder) look: film tokens, glyphs, 3D needle, Metal/AGSL/GLSL shaders, waiting animation guide |

## Changing the kit

Everything here is generated. The sources are `tokens.py` (colours, type, spacing, radius, motion) and the mark geometry,
which is the same as `Tools/build_icon_artwork.py` in the Apple repo. Change the source and regenerate rather than editing files by hand.
