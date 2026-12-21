# Page 01 — Prompt

**Owner:** Prompt-Format (PF)

## Generation Log

| Page/Panel | Lock Version | Bible Version | Status/Retake Notes |
| --- | --- | --- | --- |
| Page 01 | v1.1.0 | v1.1.0 | |

## Pre-Generation Assembly Gate (PF)

**Field order**
- [ ] Standalone: `Style:` → `Scene:` → character blocks → `Camera:` → `Location:` (optional) → `Atmosphere:`
- [ ] Multi-panel: `Style:` → layout header with position + % cues → each panel begins with `Scene:` → character blocks → `Camera:` → `Location:` (optional) → `Atmosphere:`
- [ ] `Scene:` holds only what is not attached to characters (visible environment, set pieces, background objects)
- [ ] Character blocks repeat per visible person in the order Character, Clothes, Hands, Expression, Dialogue, Pose; supporting figure first when Spatial Anchor applies; unseen subfields omitted without reordering; `Dialogue:` omitted if silent
- [ ] `Camera:` contains viewpoint, angle, height, shot distance, lens, perspective, crop ONLY — no scene details
- [ ] `Location:` appears only if it adds a broader setting anchor not already in `Scene:`

**Layout**
- [ ] Multi-panel positions and % width × % height match the Page Map in `panel-specs/` exactly
- [ ] Panels located by position + % cues (e.g., `Top-right (55% W × 45% H)`); no `PANEL 1:` / `INSERT:` title text
- [ ] About 4 panels maximum per page (3 major + 0–2 inserts within that limit)

**Wording**
- [ ] Every block copied verbatim from its owning file (`visual-bible.md`, `continuity-locks.md`, `panel-specs/`)
- [ ] No "same as", "still", "again", or "as before"; current state repeated in full in every panel
- [ ] No sequential process language; no backward pointers; every prompt standalone
- [ ] Positive phrasing; constraints only for predictable failures; no long negative lists
- [ ] No "underexposed" or "crushed shadows"
- [ ] Dialogue is one short line of 6 words or fewer, or blank bubbles for lettering later
- [ ] No invisible or empty subfields left in; no duplicate instructions
- [ ] No model-addressed meta-instructions (e.g., "make sure", "ignore")
- [ ] One fence per page

## Copy-Ready Fence — Standalone Image

```text
Style: [verbatim Style lock from visual-bible.md]
Scene: [visible environment, set pieces, background objects — nothing attached to characters]
Character: [supporting/anchor figure first; verbatim Character Anchor: identity + proportions]
Clothes: [present-state clothing as visible geometry]
Hands: [left/right, visible, open/gripping, object, contact point]
Expression: [exact expression level, blush/tears]
Dialogue: "[6 words or fewer]" — omit this line if silent
Pose: [frozen instant: torso, head, limbs, support, contacts]
Camera: [viewpoint, angle, height, shot distance, lens 24/35/50/85mm, perspective, crop — no scene details]
Location: [broader setting anchor — omit if already covered in Scene:]
Atmosphere: [in-world light, weather, air, haze, color temperature]
```

## Copy-Ready Fence — Multi-Panel Page

```text
Style: [verbatim Style lock from visual-bible.md]
[Orientation | Reading order | Top-right (55% W × 45% H) | Top-left (45% W × 45% H) | Bottom full-width (100% W × 55% H) | Bottom-right inset (22% W × 20% H)]

Top-right (55% W × 45% H)
Scene: [this panel's visible environment, set pieces, background objects]
Character: [supporting/anchor figure first; verbatim Character Anchor]
Clothes: [present-state clothing as visible geometry]
Hands: [left/right, visible, open/gripping, object, contact point]
Expression: [exact expression level, blush/tears]
Dialogue: "[6 words or fewer]" — omit this line if silent
Pose: [frozen instant: torso, head, limbs, support, contacts]
Camera: [viewpoint, angle, height, shot distance, lens, perspective, crop — no scene details]
Location: [only if distinct from Scene:]
Atmosphere: [light, weather, air, haze, color temperature]

Top-left (45% W × 45% H)
Scene:
Character:
Clothes:
Hands:
Expression:
Pose:
Camera:
Atmosphere:

Bottom full-width (100% W × 55% H)
Scene:
Character:
Clothes:
Hands:
Expression:
Dialogue:
Pose:
Camera:
Atmosphere:

Bottom-right inset (22% W × 20% H)
Scene:
Character:
Pose:
Camera:
```

## Optional Fence — T20 Reference-Image Continuation

```text
Use the supplied image as the primary continuity reference.
Preserve unchanged: facial identity, apparent age, hair shape/color, body proportions, visible outfit construction/colors, recurring accessories, environment architecture, palette, rendering style, lighting direction.
Change only: [pose] [expression] [camera] [specific new object/event]
New frozen scene:
Style:
Scene:
Character:
Clothes:
Hands:
Expression:
Pose:
Camera:
Atmosphere:
```

## Optional Fence — T21 Reference-Image Correction

```text
Use the supplied image as the source.
Keep unchanged: [identity] [hair] [outfit] [environment] [composition elements that are correct]
Change: [wrong detail → corrected visible state]
Final state: [corrected image described positively and literally]
Style:
Scene:
Character:
Clothes:
Hands:
Expression:
Pose:
Camera:
Atmosphere:
```

Field notes:
- Replace the example position + % cues with the exact cues from the Page Map.
- Additional visible people repeat the Character → Pose block, supporting figure first when Spatial Anchor applies.
- Remove all bracketed guidance before copying.
