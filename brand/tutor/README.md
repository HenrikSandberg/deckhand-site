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
