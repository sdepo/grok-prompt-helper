# Page 01 — Panel Specs

**Owners:** Visual Director (VD) + Storyboard & Continuity (SB); QC recorded by Main
**Framework Version:** v2.0.1 · **Project Version:** v0.1 (template)
**Lock Version referenced:** v0.1
**Bible Version referenced:** v0.1
**Reference:** `reference/visual-director-template-pack.md` (T18 Insert Shot, T19 Comic / Manga Page) — planning reference only

> Each spec field notes where it lands in the prompt fence: `→ Field:` or **[Internal QC only]**. Persistent story state (wardrobe, persistent props/marks/injuries) is referenced from `continuity-locks.md` by the range covering the Panel ID. **Transient per-panel state** (hands, contacts, support, head direction, gaze, expression) is recorded here, in each panel's Character Physical Inventory.

## Page Map (VD)

- **Orientation:** portrait | landscape | square
- **Reading direction:** left-to-right | right-to-left | top-to-bottom → layout header
- **Panel count:** __ panels total — default **3–4**; **5 (3 major + 2 overlapping inserts)** only as an explicit exception: reason ___
- **Gutters:** visible margin between panels (e.g., ~2% of page width); panel sizes leave room for gutters → layout header
- **Exact panel positions and sizes** (position + % width × % height; these cues are reused verbatim in the prompt's layout header, listed in reading order):

| Panel ID | Cue (position + %) | Role | Function / beat |
| --- | --- | --- | --- |
| P01-A | e.g., Top-left (48% W × 46% H) | major | establishing |
| P01-B | e.g., Top-right (48% W × 46% H) | major | peak |
| P01-C | e.g., Bottom full-width (96% W × 50% H) | major | aftermath |
| P01-D | e.g., Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of P01-C) | overlapping insert | detail |

- **Panel hierarchy:** largest panel = ___ because it contains ___ (the decisive story beat). **[Internal QC only]** (expressed through panel size in the layout header)
- **Page rhythm:** e.g., quiet → explosive → quiet | wide → close → wide | setup → escalation → punchline. **[Internal QC only]**

### Inserts (0–1 within the 3–4 default; 2 only in the 5-panel exception; T18)
| Panel ID | Insert cue (position + %, overlapping …) | Detail shown | Storytelling question it answers | Region covered (keep faces / key hands / bubbles out) |
| --- | --- | --- | --- | --- |
| | | | | |

> An insert must answer a storytelling question. Do not add inserts for decoration. Every insert is marked **overlapping** and names the panel region it covers, so Grok Imagine does not add an extra row.

---

## [Panel ID] — [Position cue, e.g., Top-left (48% W × 46% H)]

### Beat & Visual Intention (VD)
- **Beat role (optional):** e.g., setup / peak / aftermath / reveal — **[Internal QC only]**
- **Transition in (optional):** e.g., moment-to-moment / action-to-action / subject-to-subject / scene-to-scene / aspect-to-aspect — **[Internal QC only]**
- **Silent (ma) pause:** yes | no — **[Internal QC only]**
- **Visual intention:** — **[Internal QC only]**

### Scene (not attached to characters)
- **Visible environment, set pieces, background objects:** → `Scene:`
- **Broader setting anchor (only if distinct from the above):** → `Location:`
- **Light, weather, air:** → `Atmosphere:`

### Camera Plan (VD) — camera only, no scene details
- **Viewpoint:** → `Camera:`
- **Angle:** → `Camera:`
- **Height:** → `Camera:`
- **Shot distance:** → `Camera:`
- **Lens (starting default):** 24mm | 35mm | 50mm | 85mm → `Camera:`
- **Perspective:** → `Camera:`
- **Crop:** → `Camera:`
- **Screen direction:** → `Camera:` as shot orientation; subject facing → `Pose:`
- **Focal priority:** — **[Internal QC only]** (may be reflected by crop)
- **Approved effects:** → `Scene:` (environmental) or `Pose:` (attached to a body)

### Exact Frozen Instant Declaration (SB)
> One photographable instant. Zero process language (no "then", "starts to", "after"). → `Pose:` (+ `Hands:`)

### Characters Present Only
> Anti-element-mixing list: only these characters and objects may appear in this panel. → enforced by which character blocks and `Scene:` objects appear; otherwise **[Internal QC only]**
- Characters:
- Objects / props:

### Spatial Anchor Order
> When one figure supports another, list the supporting figure completely first, regardless of reading order.
1.
2.

### Character Physical Inventory
Repeat per character, in Spatial Anchor Order. Reference present state as `locks: [Character] @ [Panel ID]`.

#### [Character]
- **Identity:** verbatim Permanent Identity from `visual-bible.md` (incl. explicit adult status), visible traits only → `Character:`
- **Frame placement:** left / center / right of the panel → `Pose:`
- **Relative height (only when both characters present):** → `Pose:`
- **Torso lean / facing:** → `Pose:`
- **Head direction (head turn / angle):** → `Pose:`
- **Eyeline / gaze target:** → `Expression:` as `, gaze <direction/target>` (omit when no face/eyeline is visible; QC = `N/A`)
- **Limb count check:** arms __ / hands __ / legs __ (expected 2/2/2) — **[Internal QC only]**
- **Weight / support:** → `Pose:`
- **Hands:** left — (visible? open/gripping? object? contact?) ; right — (visible? open/gripping? object? contact?) → `Hands:`
- **Exact contacts:** whose + body part/object + contacts + location → `Pose:` (hand contacts may sit in `Hands:`)
- **Present-state clothes / props:** `locks: [Character] @ [Panel ID]` (visible geometry) → `Clothes:`
- **Expression level:** → `Expression:`
- **Opt-in module fields (only if enabled):** blush/tears, skin marks, anatomy visibility → see `modules/intimate-wardrobe-and-reactions.md`

### Speech Bubble Ownership & No-Go Zones
| speaker | text (≤6 words, starting default) | tail_anchor | reading_order | no_go_boxes (faces / key hands / inset-covered region) |
| --- | --- | --- | --- | --- |
| | | | 1 | |

- Text → `Dialogue:`. Tail anchor, reading order, no-go zones → short placement cue after the quoted line in `Dialogue:` (e.g., `— tail to Mara, upper left, clear of faces`), or empty bubble space in `Scene:`; otherwise **[Internal QC only]**.
- **Silent:** false (set `true` and leave the table empty if the panel has no dialogue; blank bubbles are allowed for later lettering and are written as `Dialogue: blank speech bubble, tail to [speaker], [placement]`)

### Continuity From Previous Panel
- **Changed:** persistent changes (see State Delta Log in `continuity-locks.md`, with panel-only / persistent scope) and transient per-panel changes (hands, contacts, gaze, expression)
- **Unchanged (carried locks, restated in full in the prompt):**
- **Crop visibility check:** which locked details are inside the crop
- **Contact visibility check:** is every contact essential to the beat visible from this camera angle? yes | no — if no, note the fix

---

## [Next Panel ID] — [Next position cue]

(Copy the panel sections above.)

---

## Pre-Gen Prompt QC (checks the assembled prompt fence before generating)

No numerical quality scores. Record pass/fail per check, then describe findings in words.

| Check | P01-A | P01-B | P01-C | P01-D |
| --- | --- | --- | --- | --- |
| Field order: Style → Scene → characters → Camera → Location → Atmosphere | | | | |
| `Scene:` at top of panel; `Camera:` free of scene details | | | | |
| Identity verbatim (adult status explicit); `Clothes:` from locks | | | | |
| Gaze present in `Expression:` (or `N/A`: object-only insert / rear view, no visible face/eyeline) | | | | |
| Contacts / support explicit | | | | |
| One frozen instant; wording lint (no "same as", "still wearing/holding/‹verb-ing›", "again") | | | | |
| Dialogue ≤6 words (default), tail/no-go cue | | | | |
| Layout header: reading direction, gutters, overlapping insets, panel count | | | | |

- **Strengths:**
- **Likely failure modes:**
- **Recommended fixes:**

## Post-Gen Image QC (checks the rendered image after generating)

| Check | P01-A | P01-B | P01-C | P01-D |
| --- | --- | --- | --- | --- |
| Extra limbs / hands | | | | |
| Clothing layer drift | | | | |
| Facing / contacts / support | | | | |
| Expression / gaze mismatch | | | | |
| Speech bubble ownership / placement | | | | |
| Proportion drift | | | | |
| Apparent age reads clearly adult | | | | |
| Element mixing across panels | | | | |
| Panel positions / % / reading order match Page Map; no extra row | | | | |
| Soft conflicts | | | | |

- **Strengths:**
- **Likely failure modes:**
- **Recommended fixes:**
- **Verdict:** ACCEPT | RETAKE | RE-PLAN
- **Corrective Field:** (the primary field to change, plus only fields that physically depend on it)
- **Fallback:** if the page layout keeps drifting or only one panel fails, use the per-panel generate-and-composite fallback (`SKILL.md` §8).
