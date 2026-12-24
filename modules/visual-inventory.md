# Opt-in Module — Reference Remake Visual Inventory

**Framework Version:** v2.3.4-rc1
**Status:** opt-in. Load only when the user attaches an existing page, spread, or image **and** asks for a faithful remake or close reproduction.
Normal character-reference attachments (identity, outfit, or pose references) do not load this module; they stay on mode S Section 4.
Load with core `SKILL.md` + the active mode file. Core Step 0 gate, grammar, evidence header, Rules 1–10, and Surgical Fixes always apply.

## 1. Fresh Observation Pass
- Inventory directly from what is **visibly in the attached image**; do not let a vague user paraphrase ("reproduce this scene") replace looking.
- **Hard Inspection Gate (before writing any inventory or fence):** the initial inline preview in the conversation does not count as having inspected the image.
  - If the runtime has an image-inspection, zoom, or crop tool (e.g., `view_image` or a Python crop/zoom), call it first: inspect the full image,
    then zoom/crop into each panel (or each dense quadrant of a single image) for faces, hands, clothing/coverage state, props, and lettering.
  - If no zoom/inspection tool exists, run an explicit second panel-by-panel close-read pass on the full attachment and mark tiny or unreadable
    regions `[unclear — confirm]` instead of guessing.
- Stay strictly inside core Step 0's safety gate: describe clothing and coverage states safely (garment, coverage, covering gesture),
  never write explicit nudity or anatomy-rendering instructions, and hard-stop on minors or real people in sexual/restraint contexts.
- Record observed facts only. Mark regions that are cropped, occluded, or illegible as `[unclear — confirm]`; never invent unseen details.

## 2. Compact Structured Markdown Bullets (not JSON)
Use short nested Markdown bullets. Never use JSON (it wastes tokens and its syntax can leak into the fence).
- Start the inventory with one `Inspection:` proof line naming the tool and crops used, or stating that no zoom tool was available and a 2nd close-read
  pass was run (e.g., `Inspection: zoomed/cropped Panels 1–2 via view_image` or `Inspection: no zoom tool available; 2nd close-read pass on full image`).
- **Single page or single image:** one block per panel, in reading order (`Panel 1`, `Panel 2`, ...).
- **Two-page spread:** inventory **Left Page** and **Right Page** separately, each with its own panel blocks, and add one explicit
  **Spine/gutter** note (spine position, which panels or art cross the gutter, reading direction).

### Minimum per-panel fields
- **Camera / framing:** angle, height, shot distance, viewing direction, and crop boundary exactly as drawn.
- **Environment & set pieces:** concrete architectural/room elements (floorboards, cabinets, lamp, window mullions, door frames, wall texture).
- **Figures:** every distinguishable figure: hair variation/overlap, clothing/coverage state, covering gestures, body orientation, overlap with others.
  Background crowds are reduced to `count + rough silhouette/tone` (e.g., `~12 background figures, dark mid-tone silhouettes`).
  Tag each figure with a `Screen zone` (`left` / `center` / `right`) and list figures left-to-right.
- **Facial details & expression geometry:** brows, eyes, mouth, gaze where visible or focal.
- **Speech bubbles:** exact text, shape, placement, and tail direction.
- **Unique props / background details:** distinctive objects that identify the panel, listed left-to-right with a `Screen zone`
  (`left` / `center` / `right`) for each key prop.
- **Backdrop & light source:** one dedicated line per panel naming the major background set pieces (arched or spoked windows, walls,
  shelves, floor pattern) and the primary light source with its side.

### Cross-Panel Checks (after all panels are logged)
- **Prop & position changes:** compare consecutive panels for left/right swaps of figures or props and for props that move, change hands,
  appear, or disappear; record each change on the later panel. When a shape is uncertain or partly occluded, describe its concrete geometry
  instead of guessing a label.

## 3. Source of Truth + One-Turn Delivery
- The inventory is the source of truth for the remake.
- Build the prompt fence directly from the inventory, filtered through the core Visibility Filter (Rule 4), in the **same turn**.
- Print the inventory above the evidence header, outside the fence, then the header and the fence.
- **Pre-Fence Hard Stop (`No fence until logged`):** do not emit the copy-paste prompt fence until the `Inspection:` proof line,
  all 7 mandatory per-panel fields (with explicit clothing/coverage state, covering gestures, and screen zone for every figure),
  and the Cross-Panel Check are printed above the evidence header.
- Once everything is clearly observed, deliver the inventory and fence without an unnecessary pause. **Do pause and ask**
  (marking the region `[unclear — confirm]`) when key clothing/coverage state, faces, or props are genuinely unreadable, rather than filling them in from a glance.
- Reference-remake camera geometry wins over the core Storytelling Camera Selector: copy the observed angle and crop.
- Keep Step 0 `Character:` locks verbatim and use plain color + fabric/cut wardrobe strings for what the image shows.
- **Inventory-to-Fence Carry Check:** before delivery, confirm every logged figure, key prop, backdrop & light source, speech bubble, and SFX/lettering (e.g., `"SPLASH"`) made it into the fence, and that shared `Scene:` lines do not override a panel-specific prop move or change.
- Outside the fence, add one aspect-ratio reminder matching the reference page's orientation (e.g., `2:3 (Poster)` for vertical pages; do not leave Grok Imagine on `Auto`, which defaults to `3:2` landscape).

## 4. Dense-Page Soft Advisory (outside the fence)
If the inventory reveals **more than 5 complex panels** or heavy foreground crowd/detail density, print one line outside the fence, e.g.:
`[Advisory — optional split] Dense page (7 complex panels, heavy crowd detail). Optional modular splits: standalone key panels + close-ups. Requested page format kept.`
Never silently override the user's requested page format.

## 5. Strict Fence Hygiene
Strip all inventory headings, the `Inspection:` line, panel labels, Left/Right Page labels, spine/gutter notes, advisories, and `[unclear — confirm]` markers
out of the copy-paste prompt fence so none of them render as text in Grok Imagine. Inside the fence, speech-bubble text goes only in `Dialogue:`
(with a brief placement cue), and the layout uses the mode's plain tier/zone cues.

## 6. Example — 2-Panel Inventory (expected density)
```text
Inspection: zoomed/cropped Panels 1–2 via view_image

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
- Facial details & expression geometry: woman: brows raised, eyes wide, lips parted, gaze on the man's face; man's face not visible
- Speech bubbles: oval bubble upper right, tail pointing down-left to the woman: "You're late."
- Unique props / background details: folded umbrella (left) leaning against the wall under the lantern; small puddle (center) on the floorboards

Panel 2
- Camera / framing: close-up, eye-level, framed from forehead to collarbone, man's face centered
- Environment & set pieces: blurred plank wall behind; warm lantern glow from frame left
- Backdrop & light source: blurred plank wall; warm lantern glow from frame left
- Figures:
  - Adult man (center): short tousled hair falling over the right brow, dark jacket collar turned up
- Facial details & expression geometry: brows drawn together, eyes narrowed and looking down-left, mouth set in a tight line,
  faint sweat drop at the temple
- Speech bubbles: none
- Unique props / background details: rain droplets (center) on the jacket collar

Cross-panel: Prop & position changes: the man moves from center-right behind the woman (Panel 1) to centered alone (Panel 2);
the umbrella and puddle are outside Panel 2's crop.
```
