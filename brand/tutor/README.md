# Tutor

Tutor is Deckhand's paid AI deckbuilder. Its look has one rule: **the iridescent "film" belongs to Tutor alone**.
If something shimmers, the AI is speaking. Everything else in Deckhand stays midnight and aether.

Open `index.html` (served at `/brand/tutor/`) for the live waiting animation and the four states.

## The idea

The compass needle from the Deckhand mark is Tutor's avatar. In Magic a tutor searches your library for the card you need;
here the needle spins over a thin oil film while cards riffle around it, and each key card it finds rises and turns over.
The film ramp runs aether → needle → violet → magenta → amber over midnight, so it reads as Deckhand and not as a random rainbow.

## Files

| Path | What | Use |
|---|---|---|
| `tutor.tokens.json` | Film ramp, glow sizes, uniform values per state, timings, accessibility fallbacks | Source of truth for both apps |
| `svg/deckhand-tutor.svg` | Tutor glyph in the Deckhand icon grammar (`currentColor`) | Tab/toolbar/menu icon |
| `svg/deckhand-tutor-film.svg` | Same glyph with the film gradient | "Bygg med Tutor" button, paywall |
| `svg/tutor-needle-hero.svg` | The mark's needle filled with film, on a midnight disc | Paywall, onboarding, Live Activity, 3D fallback |
| `3d/tutor-needle.glb` | Faceted needle + thin ring as separate nodes (`Needle`, `Ring`), 0.2 m tall | SceneView on Android; convert to USDZ (Reality Converter) for RealityKit |
| `shaders/TutorFilm.metal` | SwiftUI `[[stitchable]]` `colorEffect` | Film on any shape: edge glow, ring, button |
| `shaders/tutor_film.agsl` | Android `RuntimeShader` (API 33+) | Same, via `ShaderBrush`; `sweepGradient` fallback below 33 |
| `shaders/tutor-film.frag.glsl` | WebGL fragment shader | Web and this guide |
| `png/tutor-state-*.png` | Renders of rest, searching, found, uncertain | Reviews, App Store screenshots drafts |
| `tools/build_needle.py` | Generates the glb (no dependencies) | `python3 tools/build_needle.py` |

The three shaders share the same noise, ramp and uniforms (`size`, `time`, `intensity`, `speed`, `warm`, `pulse`). Change all three together.

## States

| State | When | intensity | speed | warm | needle spin | edge glow |
|---|---|---|---|---|---|---|
| Rest | Tutor buttons, paywall | 0.35 | 0.15 | 0 | 0.05 rev/s | no |
| Searching | While a build or review runs | 1.0 | 0.6 | 0 | 0.8 rev/s | yes |
| Found | Each key card; pulse 520 ms + light haptic | 1.4 | 0.3 | 0 | 0 | yes |
| Uncertain | Tutor needs an answer or lacks data | 0.55 | 0.2 | 0.7 | 0.1 rev/s | no |

Cross-fade uniforms over 400 ms. Keep "searching" on screen at least 1.2 s even if the result is cached, so a result never flashes.
The status line under the animation always shows the real server step ("Fant 312 kandidater i grønt"), driven by the session document.

## Rules

- Glow sits around card art, never over it. Card images are never tinted or covered by film.
- Text never sits on moving film; put it on a quiet midnight surface.
- Reduce Motion: film frozen (time 0), needle still, cards fade instead of fly. Status and progress stay.
- Reduce Transparency / Increase Contrast: no edge glow; a flat 2 pt aether ring instead of film.
- The demo's card faces are placeholders. The apps use real card images from Scryfall.

## v2: the source of magic (Henrik, 2026-12-15)

Henrik found v1 too flat. In v2 Tutor is glass and light instead of a solid film. The look takes its cues from the Siri AI glass, spells in the Harry Potter films, and starling murmurations.

- **The symbol** (`svg/tutor-symbol.svg`, `-outline.svg`, `-film.svg`) is a four-point spark. Its lower ray is longer, like the compass needle in the Deckhand mark, and it has a round eye in the middle. The small spark at the top right follows the icon grammar. The outline is a polar superellipse: `r(θ) = (|cosθ/0.7|^0.62 + |sinθ/b|^0.62)^(-1/0.62)`, where b is 1.18 for the lower half and 1 for the upper half, and the eye has radius 0.2. The shaders build the same shape.
- **The source** sits in the middle of the screen, because not every phone has a Dynamic Island. At rest it is the symbol in clear glass. While Tutor works it melts into a breathing orb that bubbles droplets. When Tutor is done, everything pulls back into the symbol. The glass refracts whatever is behind it, splits the light into red, green and blue at the rim, and has a rainbow rim and a caustic. `solid` fades it from the v1 film to fully clear when Tutor opens.
- **The flock** is about 1 500 to 4 000 light particles with trails. It cycles through five abstract formations, and each particle has a small delay so the shape ripples like starlings. When the cards are found, the flock forms a card, bursts into sparks, and settles back into the outline of the symbol.
- **Code:** `shaders/tutor_lens.agsl` (Android RenderEffect, API 33+) and `tutorLens` in `shaders/TutorFilm.metal` (SwiftUI `layerEffect`). `v2/index.html` is the live demo in WebGL2. Below API 33, Android draws a glowing ring instead of glass. With Reduce Motion, the flock stands still and only the glass glows.
- **Rules:** never put the glass over card art. On iOS, interactive content sits above the effect, because shader effects can't draw platform views.
