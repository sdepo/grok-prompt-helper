# Page 01 — Prompt

**Owner:** Prompt-Format (PF)
**Framework Version:** v2.2-candidate · **Project Version:** v0.1 (template)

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
- [ ] Standalone: `Style:` → `Camera:` → `Scene:` → character blocks → `Location:` (optional) → `Atmosphere:`
- [ ] Multi-panel: `Style:` → layout header (orientation, reading direction, position + % cues, gutters, overlapping insets) → each panel opens with `Camera:` as its first line, immediately followed by `Scene:` → character blocks → `Location:` (optional) → `Atmosphere:`
- [ ] T20/T21: `Style:` first → reference-image directive + PRESERVE/KEEP · CHANGE (· FINAL STATE) → `Camera:` → `Scene:` → character blocks → `Location:` (optional) → `Atmosphere:`
- [ ] `Scene:` holds only what is not attached to characters (visible environment, set pieces, background objects) and restates them concretely in every panel
- [ ] Character blocks repeat per visible person in the order Character, Clothes, Hands, Expression, Dialogue, Pose; supporting figure first when Spatial Anchor applies; unseen subfields omitted without reordering; `Dialogue:` omitted if silent
- [ ] `Expression:` uses concrete visible facial geometry (brows, eyes, mouth); no vague mood shorthand ("ready", "upset")
- [ ] `Pose:` uses explicit visible body geometry down to the `Camera:` crop boundary (torso facing, shoulders, hips, weight, leg/thigh stance when framed head-to-mid-thigh or full-body); no concept shorthand ("standing in final display pose")
- [ ] Cuffed/tied/restrained wrists: `Hands:` describes both wrists AND both visible hands/fingers (position, palm direction, finger curl/grip)
- [ ] `Expression:` carries gaze: `Expression: <facial expression>, gaze <direction/target>` (omit the gaze clause, QC `N/A`, when no face/eyeline is visible: object-only inserts, rear-view panels)
- [ ] `Camera:` contains viewpoint, angle, height, shot distance, lens, perspective, crop ONLY — no scene details
- [ ] `Location:` appears only if it adds a broader setting anchor not already in `Scene:`
- [ ] Plain text labels only (no `**bold**` asterisks from pack templates)

**Identity and wardrobe**
- [ ] `Character:` is the verbatim Permanent Identity from `visual-bible.md`, with explicit adult status, limited to traits inside the crop; it contains no clothing
- [ ] No compression: the verbatim `Character:` and the full present-state `Clothes:` (item, color/material, fit, exact visible geometry) are never paraphrased or abbreviated on any panel or page; every *included* item is copied in full
- [ ] Unified Visibility Filter: the only permitted omission is dropping **whole items** hidden by that panel's `Camera:` crop, its camera angle, or occlusion (e.g., a back bow or rear hood in a front view); partly visible items are included whole; list omissions on the header's `Omitted` line
- [ ] T20/T21 named exception: `Character:` may be shortened when the supplied reference image already locks identity, always keeping explicit adult status
- [ ] T20/T21 only: `Character:` is the verbatim Permanent Identity, or shortened when the supplied reference image already locks identity, always keeping explicit adult status
- [ ] `Clothes:` comes from `continuity-locks.md` for that character at that Panel ID (fallback: Default Scene Wardrobe only when unchanged)
- [ ] Step 0 cast check: every shown character has an explicit proportion/build cue in `Character:` (visual cues only; no cross-character comparisons; no raw `cm`/`kg`/cup codes), and every pair sharing a panel has its filled Relative Height Lock in `Pose:`

**Layout**
- [ ] Multi-panel positions and % width × % height match the Page Map in `panel-specs/` exactly; cues listed in the stated reading direction
- [ ] Panels located by position + % cues (e.g., `Top-left (48% W × 46% H)`); no `PANEL 1:` / `INSERT:` title text
- [ ] Gutters stated; every insert marked `overlapping` with the region it covers
- [ ] 3–4 panels total by default; 5 (3 major + 2 overlapping inserts) only as a documented exception
- [ ] Multi-page pacing: dense multi-beat stories are split across pages (VD gate) rather than crowded into one page
- [ ] Shot variety: adjacent panels differ in shot distance, height, angle, or framing unless a deliberate storytelling reason is noted; also checked across Page N's last panel → Page N+1's first panel
- [ ] Locked Spatial Layout & Set Geometry anchors (left-to-right bays/cells, separation cues, floor/wall anchors) are restated in `Scene:` where relevant
- [ ] Cover/title page (only when the user requested one): locked title lettering is in `Scene:` with the exact quoted title string, placement/typography, and setup beat; single-image covers allowed

**Wording**
- [ ] Identity copied verbatim from `visual-bible.md`; present state from `continuity-locks.md`; panel facts from `panel-specs/`
- [ ] No "same as", "as before", "again", "same room", "same <place/outfit/prop>", or continuation "still" ("still wearing", "still holding", "still <verb-ing>"); "holds still" is fine. Current state repeated in full in every panel
- [ ] No sequential process language; no backward pointers; every prompt standalone
- [ ] Positive phrasing; constraints only for predictable failures; no long negative lists
- [ ] No "underexposed" or "crushed shadows"
- [ ] Dialogue is one short line (starting default: 6 words or fewer), or blank bubbles for lettering later
- [ ] Only details visible in that panel's crop are included; no invisible or empty subfields; no duplicate instructions
- [ ] No model-addressed meta-instructions (e.g., "make sure", "ignore", "maintain identical"), except the prescribed T20/T21 reference-image directive lines ("Use the supplied image…" and the PRESERVE/KEEP · CHANGE · FINAL STATE lines)
- [ ] No literal `[...]` brackets left in the copy-ready fence, including the layout header
- [ ] One fence per standalone image or per page
- [ ] Assumptions and suggested dialogue are flagged outside the fence (`[Assumed — confirm]`, `[Suggested dialogue — revise/drop?]`)

## Copy-Ready Fence — Standalone Image

Pre-Fence Evidence Header (outside the fence, printed first — `SKILL.md` *Mandatory Pre-Fence Evidence Header*; no checkmarks):

```text
Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)
Beats: P1 "[≤8-word manuscript quote]" → [frozen instant]
Shots: P1 [verbatim Camera: cue]
Omitted (crop/angle/occlusion): [items or none] | Scales: [anchored prop/damage sizes or none]
```

```text
Style: [verbatim Style lock from visual-bible.md]
Camera: [viewpoint, angle, height, shot distance, lens, perspective, crop — no scene details]
Scene: [visible environment, set pieces, background objects — nothing attached to characters]
Character: [supporting/anchor figure first; verbatim Permanent Identity incl. explicit adult status — no clothing]
Clothes: [present-state clothing from continuity-locks.md as visible geometry]
Hands: [left/right, visible, open/gripping, object, contact point; if wrists are cuffed/bound: both wrists + both visible hands/fingers]
Expression: [concrete brows, eyes, mouth], gaze [direction/target]
Dialogue: "[short line]" — omit this line if silent
Pose: [frozen instant: frame placement, torso facing, shoulders, hips, weight, limbs, support, contacts, leg/thigh stance down to the crop boundary]
Location: [broader setting anchor — omit if already covered in Scene:]
Atmosphere: [in-world light, weather, air, haze, color temperature]
```

## Copy-Ready Fence — Multi-Panel Page

Example: portrait page, left-to-right reading order, 4 panels (3 major + 1 overlapping insert), within the 3–4 default.

Pre-Fence Evidence Header (outside the fence, printed first — `SKILL.md` *Mandatory Pre-Fence Evidence Header*; no checkmarks):

```text
Mode: Multi-Panel | Panels: 4/4 (4 distinct Camera: blocks)
Beats: P1 "[≤8-word manuscript quote]" → [frozen instant] · P2 ... · P3 ... · P4 ...
Shots: P1 [verbatim Camera: cue] · P2 [...] · P3 [...] · P4 [...]
Omitted (crop/angle/occlusion): [items or none] | Scales: [anchored prop/damage sizes or none]
```

```text
Style: [verbatim Style lock from visual-bible.md]
Portrait page | Reading order: left-to-right | Top-left (48% W × 46% H) | Top-right (48% W × 46% H) | Bottom full-width (96% W × 50% H) | Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of the bottom panel) | narrow white gutters between panels

Top-left (48% W × 46% H)
Camera: [viewpoint, angle, height, shot distance, lens, perspective, crop — no scene details]
Scene: [this panel's visible environment, set pieces, background objects]
Character: [supporting/anchor figure first; verbatim Permanent Identity incl. explicit adult status]
Clothes: [present-state clothing from continuity-locks.md as visible geometry]
Hands: [left/right, visible, open/gripping, object, contact point]
Expression: [facial expression], gaze [direction/target]
Dialogue: "[short line]" — omit this line if silent
Pose: [frozen instant: frame placement, torso facing, shoulders, hips, weight, limbs, support, contacts, leg/thigh stance down to the crop boundary]
Location: [only if distinct from Scene:]
Atmosphere: [light, weather, air, haze, color temperature]

Top-right (48% W × 46% H)
Camera:
Scene:
Character:
Clothes:
Hands:
Expression:
Pose:
Atmosphere:

Bottom full-width (96% W × 50% H)
Camera:
Scene:
Character:
Clothes:
Hands:
Expression:
Dialogue:
Pose:
Atmosphere:

Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of the bottom panel)
Camera:
Scene:
Character:
Expression:
```

## Optional Fence — T20 Reference-Image Continuation

Pre-Fence Evidence Header (outside the fence, printed first — `SKILL.md`; no checkmarks):

```text
Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)
Beats: P1 "[≤8-word manuscript quote]" → [frozen instant]
Shots: P1 [verbatim Camera: cue]
Omitted (crop/angle/occlusion): [items or none] | Scales: [anchored prop/damage sizes or none]
```

```text
Style: [verbatim Style lock from visual-bible.md]
Use the supplied image as the primary continuity reference.
Preserve unchanged: facial identity, adult status, apparent age, hair shape/color, body proportions, visible outfit construction/colors, recurring accessories, environment architecture, palette, rendering style, lighting direction.
Change only: [pose] [expression] [camera] [specific new object/event]
Camera: [camera only — no scene details]
Scene: [new frozen scene — visible environment, set pieces, background objects]
Character: [verbatim Permanent Identity, or shortened when the supplied reference image already locks identity, always keeping explicit adult status]
Clothes: [present-state clothing from continuity-locks.md]
Hands:
Expression: [facial expression], gaze [direction/target]
Dialogue: "[short line]" — optional; omit if silent
Pose:
Location: [optional — only if distinct from Scene:]
Atmosphere:
```

## Optional Fence — T21 Reference-Image Correction

Pre-Fence Evidence Header (outside the fence, printed first — `SKILL.md`; no checkmarks):

```text
Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)
Beats: P1 "[≤8-word manuscript quote]" → [frozen instant]
Shots: P1 [verbatim Camera: cue]
Omitted (crop/angle/occlusion): [items or none] | Scales: [anchored prop/damage sizes or none]
```

```text
Style: [verbatim Style lock from visual-bible.md]
Use the supplied image as the source.
Keep unchanged: [identity] [hair] [outfit] [environment] [composition elements that are correct]
Change: [wrong detail → corrected visible state]
Final state: [corrected image described positively and literally]
Camera: [camera only — no scene details]
Scene: [visible environment, set pieces, background objects]
Character: [verbatim Permanent Identity, or shortened when the supplied reference image already locks identity, always keeping explicit adult status]
Clothes: [present-state clothing from continuity-locks.md]
Hands:
Expression: [facial expression], gaze [direction/target]
Dialogue: "[short line]" — optional; omit if silent
Pose:
Location: [optional — only if distinct from Scene:]
Atmosphere:
```

## Main Handoff Notes (outside the fence)

Deliver these below the fence, never inside it:
- `[Assumed — confirm]` — each detail VD/SB/PF filled in that the user did not specify (prop/sash colors, whether an item stays on across scenes, pose defaults).
- `[Suggested dialogue — revise/drop?]` — each suggested dialogue line added inside the fence.

## Single-Panel Fallback Fence

Pre-Fence Evidence Header (outside the fence, printed first — `SKILL.md`; no checkmarks):

```text
Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)
Beats: P1 "[≤8-word manuscript quote]" → [frozen instant]
Shots: P1 [verbatim Camera: cue]
Omitted (crop/angle/occlusion): [items or none] | Scales: [anchored prop/damage sizes or none]
```

To retake one panel, or when the page layout keeps drifting, emit that panel alone as a standalone fence (same fields as *Copy-Ready Fence — Standalone Image*), built from its Panel ID locks, then composite (see `reference/framework-reference.md` §8). Derive the panel's aspect ratio from page dimensions × its width/height % (`reference/framework-reference.md` §8).

Field notes:
- Replace the example position + % cues with the exact cues from the Page Map.
- Additional visible people repeat the Character → Pose block, supporting figure first when Spatial Anchor applies.
- Remove all bracketed guidance before copying. The layout header is written without outer brackets; square brackets appear only around fill-in guidance.
- Lens choices, % layout syntax, and ≤6-word dialogue are starting defaults to validate in live Grok Imagine tests.
