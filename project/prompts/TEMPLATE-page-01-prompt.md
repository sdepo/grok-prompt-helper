# Page 01 — Prompt

**Owner:** Prompt-Format (PF)
**Framework Version:** v2.0.1 · **Project Version:** v0.1 (template)

## Generation Log

One row per generation run, so live Grok Imagine tests can be compared.

| Date | Page / Panel ID | Mode (fresh / T20 / T21 / per-panel fallback) | Model/Version | Aspect Ratio | Variant ID | Prompt Char Count | Lock Version | Bible Version | Post-Gen Verdict (ACCEPT / RETAKE / RE-PLAN) | Retakes / Composite? | Status/Retake Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | Page 01 | fresh | | | | | v0.1 | v0.1 | | | |

- **Variant ID:** labels the wording/layout variant under test (e.g., `layout-brackets-off`, `lens-words`), so repeated runs of the same variant can be compared.
- **Prompt Char Count:** characters inside the copy-ready fence.
- **Aspect Ratio:** page aspect ratio, or the derived panel aspect ratio for per-panel fallback runs.

## Pre-Generation Assembly Gate (PF)

**Field order (authoritative)**
- [ ] Standalone: `Style:` → `Scene:` → character blocks → `Camera:` → `Location:` (optional) → `Atmosphere:`
- [ ] Multi-panel: `Style:` → layout header (orientation, reading direction, position + % cues, gutters, overlapping insets) → each panel begins with `Scene:` → character blocks → `Camera:` → `Location:` (optional) → `Atmosphere:`
- [ ] T20/T21: `Style:` first → reference-image directive + PRESERVE/KEEP · CHANGE (· FINAL STATE) → `Scene:` → character blocks → `Camera:` → `Location:` (optional) → `Atmosphere:`
- [ ] `Scene:` holds only what is not attached to characters (visible environment, set pieces, background objects)
- [ ] Character blocks repeat per visible person in the order Character, Clothes, Hands, Expression, Dialogue, Pose; supporting figure first when Spatial Anchor applies; unseen subfields omitted without reordering; `Dialogue:` omitted if silent
- [ ] `Expression:` carries gaze: `Expression: <facial expression>, gaze <direction/target>` (omit the gaze clause, QC `N/A`, when no face/eyeline is visible: object-only inserts, rear-view panels)
- [ ] `Camera:` contains viewpoint, angle, height, shot distance, lens, perspective, crop ONLY — no scene details
- [ ] `Location:` appears only if it adds a broader setting anchor not already in `Scene:`
- [ ] Plain text labels only (no `**bold**` asterisks from pack templates)

**Identity and wardrobe**
- [ ] `Character:` is the verbatim Permanent Identity from `visual-bible.md`, with explicit adult status, limited to traits inside the crop; it contains no clothing
- [ ] T20/T21 only: `Character:` is the verbatim Permanent Identity, or shortened when the supplied reference image already locks identity, always keeping explicit adult status
- [ ] `Clothes:` comes from `continuity-locks.md` for that character at that Panel ID (fallback: Default Scene Wardrobe only when unchanged)

**Layout**
- [ ] Multi-panel positions and % width × % height match the Page Map in `panel-specs/` exactly; cues listed in the stated reading direction
- [ ] Panels located by position + % cues (e.g., `Top-left (48% W × 46% H)`); no `PANEL 1:` / `INSERT:` title text
- [ ] Gutters stated; every insert marked `overlapping` with the region it covers
- [ ] 3–4 panels total by default; 5 (3 major + 2 overlapping inserts) only as a documented exception

**Wording**
- [ ] Identity copied verbatim from `visual-bible.md`; present state from `continuity-locks.md`; panel facts from `panel-specs/`
- [ ] No "same as", "as before", "again", or continuation "still" ("still wearing", "still holding", "still <verb-ing>"); "holds still" is fine. Current state repeated in full in every panel
- [ ] No sequential process language; no backward pointers; every prompt standalone
- [ ] Positive phrasing; constraints only for predictable failures; no long negative lists
- [ ] No "underexposed" or "crushed shadows"
- [ ] Dialogue is one short line (starting default: 6 words or fewer), or blank bubbles for lettering later
- [ ] Only details visible in that panel's crop are included; no invisible or empty subfields; no duplicate instructions
- [ ] No model-addressed meta-instructions (e.g., "make sure", "ignore", "maintain identical"), except the prescribed T20/T21 reference-image directive lines ("Use the supplied image…" and the PRESERVE/KEEP · CHANGE · FINAL STATE lines)
- [ ] No literal `[...]` brackets left in the copy-ready fence, including the layout header
- [ ] One fence per standalone image or per page

## Copy-Ready Fence — Standalone Image

```text
Style: [verbatim Style lock from visual-bible.md]
Scene: [visible environment, set pieces, background objects — nothing attached to characters]
Character: [supporting/anchor figure first; verbatim Permanent Identity incl. explicit adult status — no clothing]
Clothes: [present-state clothing from continuity-locks.md as visible geometry]
Hands: [left/right, visible, open/gripping, object, contact point]
Expression: [facial expression], gaze [direction/target]
Dialogue: "[short line]" — omit this line if silent
Pose: [frozen instant: frame placement, torso, head, limbs, support, contacts]
Camera: [viewpoint, angle, height, shot distance, lens, perspective, crop — no scene details]
Location: [broader setting anchor — omit if already covered in Scene:]
Atmosphere: [in-world light, weather, air, haze, color temperature]
```

## Copy-Ready Fence — Multi-Panel Page

Example: portrait page, left-to-right reading order, 4 panels (3 major + 1 overlapping insert), within the 3–4 default.

```text
Style: [verbatim Style lock from visual-bible.md]
Portrait page | Reading order: left-to-right | Top-left (48% W × 46% H) | Top-right (48% W × 46% H) | Bottom full-width (96% W × 50% H) | Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of the bottom panel) | narrow white gutters between panels

Top-left (48% W × 46% H)
Scene: [this panel's visible environment, set pieces, background objects]
Character: [supporting/anchor figure first; verbatim Permanent Identity incl. explicit adult status]
Clothes: [present-state clothing from continuity-locks.md as visible geometry]
Hands: [left/right, visible, open/gripping, object, contact point]
Expression: [facial expression], gaze [direction/target]
Dialogue: "[short line]" — omit this line if silent
Pose: [frozen instant: frame placement, torso, head, limbs, support, contacts]
Camera: [viewpoint, angle, height, shot distance, lens, perspective, crop — no scene details]
Location: [only if distinct from Scene:]
Atmosphere: [light, weather, air, haze, color temperature]

Top-right (48% W × 46% H)
Scene:
Character:
Clothes:
Hands:
Expression:
Pose:
Camera:
Atmosphere:

Bottom full-width (96% W × 50% H)
Scene:
Character:
Clothes:
Hands:
Expression:
Dialogue:
Pose:
Camera:
Atmosphere:

Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of the bottom panel)
Scene:
Character:
Expression:
Camera:
```

## Optional Fence — T20 Reference-Image Continuation

```text
Style: [verbatim Style lock from visual-bible.md]
Use the supplied image as the primary continuity reference.
Preserve unchanged: facial identity, adult status, apparent age, hair shape/color, body proportions, visible outfit construction/colors, recurring accessories, environment architecture, palette, rendering style, lighting direction.
Change only: [pose] [expression] [camera] [specific new object/event]
Scene: [new frozen scene — visible environment, set pieces, background objects]
Character: [verbatim Permanent Identity, or shortened when the supplied reference image already locks identity, always keeping explicit adult status]
Clothes: [present-state clothing from continuity-locks.md]
Hands:
Expression: [facial expression], gaze [direction/target]
Dialogue: "[short line]" — optional; omit if silent
Pose:
Camera: [camera only — no scene details]
Location: [optional — only if distinct from Scene:]
Atmosphere:
```

## Optional Fence — T21 Reference-Image Correction

```text
Style: [verbatim Style lock from visual-bible.md]
Use the supplied image as the source.
Keep unchanged: [identity] [hair] [outfit] [environment] [composition elements that are correct]
Change: [wrong detail → corrected visible state]
Final state: [corrected image described positively and literally]
Scene: [visible environment, set pieces, background objects]
Character: [verbatim Permanent Identity, or shortened when the supplied reference image already locks identity, always keeping explicit adult status]
Clothes: [present-state clothing from continuity-locks.md]
Hands:
Expression: [facial expression], gaze [direction/target]
Dialogue: "[short line]" — optional; omit if silent
Pose:
Camera: [camera only — no scene details]
Location: [optional — only if distinct from Scene:]
Atmosphere:
```

## Single-Panel Fallback Fence

To retake one panel, or when the page layout keeps drifting, emit that panel alone as a standalone fence (same fields as *Copy-Ready Fence — Standalone Image*), built from its Panel ID locks, then composite (see `SKILL.md` §8). Derive the panel's aspect ratio from page dimensions × its width/height % (`SKILL.md` §8).

Field notes:
- Replace the example position + % cues with the exact cues from the Page Map.
- Additional visible people repeat the Character → Pose block, supporting figure first when Spatial Anchor applies.
- Remove all bracketed guidance before copying. The layout header is written without outer brackets; square brackets appear only around fill-in guidance.
- Lens choices, % layout syntax, and ≤6-word dialogue are starting defaults to validate in live Grok Imagine tests.
