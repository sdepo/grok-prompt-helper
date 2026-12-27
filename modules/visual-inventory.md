# Opt-in Module — Reference Remake Visual Inventory

**Framework Version:** v2.4.7
**Status:** opt-in. Load only when the user attaches an existing page, spread, or image **and** asks for a faithful remake or close reproduction (normal character-reference attachments stay on mode S Section 4).
Load with core `SKILL.md` + the active mode file. Core Step 0 locks, grammar, evidence header, Rules 1–10, prompt-only default, and Surgical Fixes always apply.

## 1. Fresh Observation Pass
- Inventory directly from what is **visibly in the attached image**; never let a vague paraphrase replace looking.
- Always inventory the user's **original attached image**—never an earlier generated draft unless the user explicitly asks to image-edit that draft. If unreachable, ask the user to reattach it.
- **Hard Inspection Gate (before writing any inventory or fence):** the initial inline preview does not count as having inspected the image.
  - **Default (normal chat close-reading):** closely read the attached image panel by panel in reading order, then run an explicit second close-read pass focused on unresolved, narrative-critical regions—lower-body garments/props, every visible face, and every hand-to-prop contact. Mark unreadable regions `[unclear — confirm]`. Use the crop pass below only when a crop/zoom tool is actually available and a region stays unclear after the close-read.
  - **Optional crop-tool escalation (only when needed and a crop/zoom tool is available, e.g., `view_image` or Python crop/zoom):** run this bounded **Grid-First 2-Stage Crop Pass**:
    - **Grid Pass (mandatory first read):** save and open 1 preview copy with a **100 px numbered coordinate grid** so every crop box is measured, not guessed.
    - **Stage 1 — Per-Panel / Inset Raw Crops (mandatory):** take individual padded (~10–20%) roughly square **`400–800 px`** raw crops of every primary panel and every overlapping inset (split/pad wide thin strips; never pack into a contact sheet; keep raw pixels untouched). Check exact panel count, borders, inset placement, bubble shapes/fills, and background props.
    - **Stage 2 — Bounded Tight Focal Crops:** cover at least **1 tight focal crop per active foreground figure** + **every hand-to-prop contact**, plus **lower-body pose/coverage edges** and **dense impact insets or small SFX/lettering**. Apply a **2× Lanczos upscale** to tiny crops under 300 px. Skip background figures unless plot-critical.
    - **Optional Dark-Scene Color Helper (0–1 read):** on dark-on-dark color scenes, inspect 1 read-only mildly **gamma-lifted copy (`gamma ≈ 1.8`)** strictly for hidden structure/seams; raw crops remain sole truth for palette, lighting, and mood.
  - **Coverage & Soft Budget:** treat **~8–10 crop reads total** (including grid and any gamma helper) as a soft budget. Prioritize **unresolved, narrative-critical regions first—lower-body garments/props and every visible face**—before revisiting already-clear panels, and reconcile inspected regions against the panel inventory before drafting.
  - Inspect every saved crop before relying on it; re-crop if a box misses its target. Use surrounding context for ambiguous props (e.g., ceramic shards + wet mop + crash SFX).
  - Report only inspection actions actually completed; never claim unused tools.
- Log factual pose geometry and clothing/coverage state as seen—including displaced garments, raised/parted skirt coverage, and any visible undergarments—as normal `Clothes:`/`Pose:` facts, and apply concrete 18+ age anchors per Step 0.
- Record observed facts only. Mark occluded/off-frame regions `[not visible]`, and visible but low-res/illegible/ambiguous regions `[unclear — confirm]`.

## 2. Compact Structured Markdown Bullets (not JSON)
Use short nested Markdown bullets (never JSON).
- Start with one `Inspection:` proof line naming the **exact count and concrete names of only the crops actually opened** (e.g., `Inspection: 9 reads: grid, P1_inset, P2_main, P3_bottom, P1_impact_2x, P2_center_face, P2_center_lower, P2_man_face, P2_hands_2x`), or stating that no zoom tool was available and a 2nd close-read pass was run.
- Directly below it, add one mandatory `Panel count & layout:` line locking exact panel count and border geometry, distinguishing primary panels from small overlapping insets with each inset's relative size and position (e.g., `Panel count & layout: 3 primary panels + 1 small overlapping inset (~20% wide) over the upper-right corner of the top panel`).
- **Single page/image:** one block per panel in reading order (`Panel 1`, `Panel 2`, ...).
- **Two-page spread:** inventory **Left Page** and **Right Page** separately plus one **Spine/gutter** note (spine position, art crossing gutter, reading direction).

### Minimum per-panel fields (fixed 6-line template, this order)
Fill every panel block with these 6 fields in fixed order (write `none` when N/A, `[not visible]` when occluded/cropped):
```text
- Camera / framing: <angle, height, shot distance, viewing direction, crop boundary as drawn>
- Environment, backdrop & light: <concrete room/architectural elements, major background set pieces + primary light source and side>
- Figures: <every distinguishable figure, left-to-right, tagged with Screen zone (left / center / right): hair, clothing/coverage state, covering gestures, body orientation, overlap; always give concrete headcounts or tight ranges (`~10–12 seated adult women`, `2 men in dark suits`) rather than bare `multiple`/`many`/`several`; background crowds as count + silhouette/tone>
- Facial details & expression geometry: <brows, eyes, mouth, gaze where visible or focal>
- Speech bubbles / SFX: <exact text, shape, placement, tail direction; SFX/lettering>
- Unique props / background details: <distinctive panel-identifying objects, left-to-right, tagged with Screen zone>
```

### Cross-Panel Checks (after all panels)
- **Prop & position changes:** compare consecutive panels for left/right swaps and props that move, change hands, appear, or disappear; describe uncertain shapes by concrete geometry instead of guessing.

## 3. Source of Truth + One-Turn Delivery
- Build the prompt fence directly from the inventory, filtered through core Rule 4, in the **same turn**. Print the inventory above the evidence header, outside the fence.
- **Pre-Fence Hard Stop (`No fence until logged`):** never emit a fence until `Inspection:`, `Panel count & layout:`, all 6 mandatory per-panel fields in fixed order (with explicit clothing/coverage state, covering gestures, and screen zone per figure), and the Cross-Panel Check are printed above the header.
- Verify the final fence matches `Panel count & layout:` (exact panel count and border geometry).
- Deliver without pausing once clearly observed; **do pause and ask** (marking `[unclear — confirm]`) when key clothing/coverage state, faces, or props are genuinely unreadable (never pause solely for background extras or distant text).
- Reference-remake camera geometry wins over the core Storytelling Camera Selector. Keep Step 0 `Character:` locks verbatim and use plain color + fabric/cut strings.
- **Inventory-to-Fence Carry Check:** confirm every logged figure, key prop, backdrop/light source, speech bubble, and SFX/lettering made it into the fence, shared `Scene:` doesn't erase panel-specific prop moves, and every figure's factual **lower-body pose** and **visible adult garment/undergarment coverage** carried into `Pose:` and `Clothes:` without softening.
- Outside the fence, add one aspect-ratio reminder matching the reference's orientation: `2:3 (Poster)` for vertical pages (never `Auto`); **only when a horizontal two-page spread is requested**, recommend `3:2 (Photo Print)` or `4:3 (Presentation)` (or splitting into two separate `2:3 (Poster)` prompts).

## 4. Dense-Page Soft Advisory (outside the fence)
If the inventory shows **>5 complex panels** or heavy foreground crowd density, print one outside-fence line:
`[Advisory — optional split] Dense page (7 complex panels, heavy crowd detail). Optional modular splits: standalone key panels + close-ups. Requested page format kept.`
Never silently override the requested format.

## 5. Strict Fence Hygiene
Strip all inventory headings, `Inspection:`, `Panel count & layout:`, panel/page labels, spine/gutter notes, advisories, `[not visible]`, and `[unclear — confirm]` out of the fence. Inside the fence, speech-bubble text goes only in `Dialogue:`, and layout uses plain tier/zone cues.
Inside the fence, NEVER write: (1) standalone non-visibility placeholders (`[not visible]`, `[unclear — confirm]`, `Hands: not fully visible`, `Expression: not visible`, `Clothes: none visible`, `hidden`, `obscured`)—omit the entire line per Rule 4 (valid spatial cues like `"arm reaching out of frame"` are fine); (2) `"A or B"` visual hedging (`kneeling or leaning`, `uniforms or robes`)—commit to one observed choice and put uncertainty in `[Assumed — confirm]` outside; or (3) bare uncounted crowd words (`multiple`, `many`, `several`) without a concrete count or tight range.

## 6. Example — 2-Panel Inventory (expected density)
```text
Inspection: 5 reads: grid, P1_main, P2_main, P1_woman_face, P2_man_face
Panel count & layout: 2 panels: full-width top panel + full-width bottom close-up

Panel 1
- Camera / framing: eye-level medium-wide, slight left three-quarter view, framed heads to knees
- Environment, backdrop & light: narrow wooden-floored hallway, vertical plank wall panels, closed sliding door at right; wall-mounted brass lantern glowing at upper left
- Figures:
  - Adult woman (left): long straight dark hair tied low, pale cardigan over dark blouse, long skirt; facing right in profile, left side partly overlapped by door frame
  - Adult man (center-right): short tousled hair, dark jacket with rolled sleeves; seen from behind three-quarter, shoulder overlapping the woman's right arm
- Facial details & expression geometry: woman: brows raised, eyes wide, lips parted, gaze on the man's face; man's face [not visible]
- Speech bubbles / SFX: oval bubble upper right, tail pointing down-left to the woman: "You're late."
- Unique props / background details: folded umbrella (left) leaning against wall under lantern; small puddle (center) on floorboards

Panel 2
- Camera / framing: close-up, eye-level, framed from forehead to collarbone, man's face centered
- Environment, backdrop & light: blurred plank wall behind; warm lantern glow from frame left
- Figures:
  - Adult man (center): short tousled hair falling over right brow, dark jacket collar turned up
- Facial details & expression geometry: brows drawn together, eyes narrowed looking down-left, mouth tight, faint sweat drop at temple
- Speech bubbles / SFX: none
- Unique props / background details: rain droplets (center) on jacket collar

Cross-panel: Prop & position changes: man moves from center-right behind the woman (Panel 1) to centered alone (Panel 2); umbrella and puddle are outside Panel 2's crop.
```
