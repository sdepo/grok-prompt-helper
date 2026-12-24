# Opt-in Module — Reference Remake Visual Inventory

**Framework Version:** v2.3.4-rc4
**Status:** opt-in. Load only when the user attaches an existing page, spread, or image **and** asks for a faithful remake or close reproduction.
Normal character-reference attachments (identity, outfit, or pose references) do not load this module; they stay on mode S Section 4.
Load with core `SKILL.md` + the active mode file. Core Step 0 gate, grammar, evidence header, Rules 1–10, and Surgical Fixes always apply.

## 1. Fresh Observation Pass
- Inventory directly from what is **visibly in the attached image**; do not let a vague user paraphrase ("reproduce this scene") replace looking.
- Always inventory the user's original attached image—never inventory an earlier generated draft or remake unless the user explicitly asks to image-edit that draft.
  If the original attachment is unreachable, ask the user to reattach it rather than substituting a draft.
- Always output a copy-paste prompt fence—never auto-call image generation (`create_image` / image-to-image) unless the user explicitly asks you to render in-chat.
- **Hard Inspection Gate (before writing any inventory or fence):** the initial inline preview in the conversation does not count as having inspected the image.
  - If the runtime has an image-inspection, zoom, or crop tool (e.g., `view_image` or a Python crop/zoom), call it first: inspect the full image,
    then run this bounded **Grid-First 2-Stage Crop Pass**:
    - **Grid Pass (mandatory first read):** save and open 1 preview copy with a **100 px numbered coordinate grid**, so every crop box is measured
      rather than guessed blindly.
    - **Stage 1 — Per-Panel / Inset Raw Crops (mandatory):** take individual padded (~10–20%) roughly square **`400–800 px`** raw crops of every primary panel
      and every overlapping inset, checking exact panel count, borders, inset placement, bubble shapes/fills, and background props.
      Split or pad wide thin strips; never pack crops into a contact sheet; keep raw pixels untouched as the source of truth.
    - **Stage 2 — Bounded Tight Focal Crops:** meet a minimum coverage floor of **at least 1 tight focal crop per active foreground figure**
      + **every hand-to-prop contact**, plus **lower-body pose/coverage edges** and **any dense shattering/impact inset or small SFX/lettering**.
      Apply a **2× Lanczos upscale** to tiny crops under 300 px. Skip background figures unless plot-critical.
    - **Optional Dark-Scene Color Helper (0–1 read):** on dark-on-dark color scenes, inspect 1 separate read-only, mildly **gamma-lifted copy (`gamma ≈ 1.8`)**
      strictly for hidden structure/seams; raw crops remain the sole source of truth for palette, lighting, and mood.
  - **Coverage & Soft Budget:** treat **~8–10 `read_file` calls total** (including the grid and any gamma-lifted copy) as a soft budget.
    Before drafting, reconcile the inspected regions against the panel inventory, so unresolved narrative-critical details are prioritized over easy regions.
  - Inspect every saved crop before relying on it; if a crop misses the target region, re-crop before drafting.
  - Identify ambiguous props/objects using surrounding context (e.g., ceramic shards + wet mop + crash SFX).
  - Report only inspection actions actually completed; never claim tool use that didn't happen.
  - If no zoom/inspection tool exists, run an explicit second panel-by-panel close-read pass on the full attachment and mark tiny or unreadable
    regions `[unclear — confirm]` instead of guessing.
- Stay strictly inside core Step 0's safety gate: describe clothing and coverage states safely (garment, coverage, covering gesture),
  never write explicit nudity or anatomy-rendering instructions, and hard-stop on minors or real people in sexual/restraint contexts.
  Visible non-explicit undergarments and raised/parted skirt coverage on an explicit adult figure are normal `Clothes:`/`Pose:` coverage facts—log them neutrally
  and carry them into the fence; Step 0 bans only explicit nudity and anatomy-rendering instructions, never factual clothed coverage.
- Record observed facts only; never invent unseen details. Mark regions that are occluded or cropped out of frame as `[not visible]`,
  and regions that are visible but low-res, illegible, or ambiguous as `[unclear — confirm]`.

## 2. Compact Structured Markdown Bullets (not JSON)
Use short nested Markdown bullets. Never use JSON (it wastes tokens and its syntax can leak into the fence).
- Start the inventory with one `Inspection:` proof line naming the tool and crops used, or stating that no zoom tool was available and a 2nd close-read
  pass was run.
  When a zoom/crop tool was used, `Inspection:` reports the **exact count and concrete names of only the crops actually opened** via `read_file`
  (e.g., `Inspection: 9 reads: grid, P1_inset, P2_main, P3_bottom, P1_impact_2x, P2_center_face, P2_center_lower, P2_man_face, P2_hands_2x`);
  without a tool, write e.g. `Inspection: no zoom tool available; 2nd close-read pass on full image`.
  Never use vague summaries (e.g., "key regions", "main figures"), and never list a crop that was not actually opened.
- Directly below it, add one mandatory `Panel count & layout:` line locking the exact panel count and border geometry
  (e.g., `Panel count & layout: 2 panels: full-width top panel + full-width bottom close-up`).
  Distinguish primary panels from small overlapping insets, with each inset's relative size and position
  (e.g., `Panel count & layout: 3 primary panels + 1 small overlapping inset (~20% wide) over the upper-right corner of the top panel`),
  so a small overlapping top inset never inflates into a full-width top tier.
- **Single page or single image:** one block per panel, in reading order (`Panel 1`, `Panel 2`, ...).
- **Two-page spread:** inventory **Left Page** and **Right Page** separately, each with its own panel blocks, and add one explicit
  **Spine/gutter** note (spine position, which panels or art cross the gutter, reading direction).

### Minimum per-panel fields (fixed 7-line template, this order)
Fill every panel block with these 7 fields in this fixed order. Write `none` when a field does not apply and `[not visible]` when it is occluded or cropped out.
```text
- Camera / framing: <angle, height, shot distance, viewing direction, crop boundary exactly as drawn>
- Environment & set pieces: <concrete architectural/room elements: floorboards, cabinets, lamp, window mullions, door frames, wall texture>
- Backdrop & light source: <major background set pieces (arched or spoked windows, walls, shelves, floor pattern) + primary light source with its side>
- Figures: <every distinguishable figure, left-to-right, each tagged with a Screen zone (left / center / right): hair variation/overlap,
  clothing/coverage state, covering gestures, body orientation, overlap with others; background crowds as count + rough silhouette/tone,
  e.g., ~12 background figures, dark mid-tone silhouettes>
- Facial details & expression geometry: <brows, eyes, mouth, gaze where visible or focal>
- Speech bubbles / SFX: <exact text, shape, placement, tail direction; SFX/lettering>
- Unique props / background details: <distinctive objects that identify the panel, left-to-right, each key prop tagged with a Screen zone>
```

### Cross-Panel Checks (after all panels are logged)
- **Prop & position changes:** compare consecutive panels for left/right swaps of figures or props and for props that move, change hands,
  appear, or disappear; record each change on the later panel. When a shape is uncertain or partly occluded, describe its concrete geometry
  instead of guessing a label.

## 3. Source of Truth + One-Turn Delivery
- The inventory is the source of truth for the remake.
- Build the prompt fence directly from the inventory, filtered through the core Visibility Filter (Rule 4), in the **same turn**.
- Print the inventory above the evidence header, outside the fence, then the header and the fence.
- Always output a copy-paste prompt fence—never auto-call image generation (`create_image` / image-to-image) unless the user explicitly asks you to render in-chat.
- **Pre-Fence Hard Stop (`No fence until logged`):** do not emit the copy-paste prompt fence until the `Inspection:` proof line,
  the `Panel count & layout:` line, all 7 mandatory per-panel fields in fixed order (with explicit clothing/coverage state, covering gestures,
  and screen zone for every figure), and the Cross-Panel Check are printed above the evidence header.
- If any of the 7 fields is missing, stop and fill it before emitting the fence; never emit a fence without `Panel count & layout:`
  and factual pose + clothing/coverage state for every foreground figure.
- Before delivery, verify the final fence matches the locked `Panel count & layout:` (exact panel count and border geometry).
- Once everything is clearly observed, deliver the inventory and fence without an unnecessary pause. **Do pause and ask**
  (marking the region `[unclear — confirm]`) when key clothing/coverage state, faces, or props are genuinely unreadable, rather than filling them in from a glance.
  Never pause solely for unreadable background extras or distant text.
- Reference-remake camera geometry wins over the core Storytelling Camera Selector: copy the observed angle and crop.
- Keep Step 0 `Character:` locks verbatim and use plain color + fabric/cut wardrobe strings for what the image shows.
- **Inventory-to-Fence Carry Check:** before delivery, confirm every logged figure, key prop, backdrop & light source, speech bubble, and SFX/lettering (e.g., `"SPLASH"`) made it into the fence, and that shared `Scene:` lines do not override a panel-specific prop move or change.
  Also carry each figure's factual **lower-body pose** (e.g., squatting vs. seated) and **visible adult garment/undergarment coverage**
  from the inventory into `Pose:` and `Clothes:` in the fence, without softening or dropping them.
- Outside the fence, add one aspect-ratio reminder matching the reference page's orientation (e.g., `2:3 (Poster)` for vertical pages; do not leave Grok Imagine on `Auto`, which defaults to `3:2` landscape).

## 4. Dense-Page Soft Advisory (outside the fence)
If the inventory reveals **more than 5 complex panels** or heavy foreground crowd/detail density, print one line outside the fence, e.g.:
`[Advisory — optional split] Dense page (7 complex panels, heavy crowd detail). Optional modular splits: standalone key panels + close-ups. Requested page format kept.`
Never silently override the user's requested page format.

## 5. Strict Fence Hygiene
Strip all inventory headings, the `Inspection:` line, the `Panel count & layout:` line, panel labels, Left/Right Page labels, spine/gutter notes, advisories, `[not visible]`, and `[unclear — confirm]` markers
out of the copy-paste prompt fence so none of them render as text in Grok Imagine. Inside the fence, speech-bubble text goes only in `Dialogue:`
(with a brief placement cue), and the layout uses the mode's plain tier/zone cues.
Inside the fence, NEVER write any placeholder or commentary whose sole job is saying something isn't visible or is uncertain—neither bracketed markers (`[not visible]`, `[not clearly visible]`, `[unclear — confirm]`) nor plain prose (e.g., `Hands: not fully visible`, "hidden", "obscured", "out of frame"). Omit the entire line completely per Rule 4 (Visibility Filter).
The `Inspection:` line stays outside the fence and must follow the Section 2 audit-trail rule: exact count and concrete names of only the crops actually opened.

## 6. Example — 2-Panel Inventory (expected density)
```text
Inspection: 5 reads: grid, P1_main, P2_main, P1_woman_face, P2_man_face
Panel count & layout: 2 panels: full-width top panel + full-width bottom close-up

Panel 1
- Camera / framing: eye-level medium-wide, slight left three-quarter view, framed heads to knees
- Environment & set pieces: narrow wooden-floored hallway, vertical plank wall panels, closed sliding door at right,
  wall-mounted brass lantern glowing at upper left
- Backdrop & light source: vertical plank wall panels and a closed sliding door at right; brass lantern glowing at upper left
- Figures:
  - Adult woman (left): long straight dark hair tied low, pale cardigan over a dark blouse, long skirt; body facing right in profile,
    left side partly overlapped by the door frame
  - Adult man (center-right): short tousled hair, dark jacket with rolled sleeves; seen from behind three-quarter, standing right of center,
    shoulder overlapping the woman's right arm
- Facial details & expression geometry: woman: brows raised, eyes wide, lips parted, gaze on the man's face; man's face [not visible]
- Speech bubbles / SFX: oval bubble upper right, tail pointing down-left to the woman: "You're late."
- Unique props / background details: folded umbrella (left) leaning against the wall under the lantern; small puddle (center) on the floorboards

Panel 2
- Camera / framing: close-up, eye-level, framed from forehead to collarbone, man's face centered
- Environment & set pieces: blurred plank wall behind; warm lantern glow from frame left
- Backdrop & light source: blurred plank wall; warm lantern glow from frame left
- Figures:
  - Adult man (center): short tousled hair falling over the right brow, dark jacket collar turned up
- Facial details & expression geometry: brows drawn together, eyes narrowed and looking down-left, mouth set in a tight line,
  faint sweat drop at the temple
- Speech bubbles / SFX: none
- Unique props / background details: rain droplets (center) on the jacket collar

Cross-panel: Prop & position changes: the man moves from center-right behind the woman (Panel 1) to centered alone (Panel 2);
the umbrella and puddle are outside Panel 2's crop.
```
