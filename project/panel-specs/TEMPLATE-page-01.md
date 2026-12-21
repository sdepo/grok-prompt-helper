# Page 01 — Panel Specs

**Owners:** Visual Director (VD) + Storyboard & Continuity (SB)
**Lock Version referenced:** v1.1.0
**Bible Version referenced:** v1.1.0
**Reference:** `reference/visual-director-template-pack.md` (T18 Insert Shot, T19 Comic / Manga Page)

## Page Map (VD)

- **Orientation:** portrait | landscape | square
- **Reading direction:** left-to-right | right-to-left | top-to-bottom
- **Panel count:** __ major panels (default 3) + __ inserts (0–2)
- **Exact panel positions and sizes** (position + % width × % height; these cues are reused verbatim in the prompt's layout header):

| Cue (position + %) | Role | Function / beat |
| --- | --- | --- |
| e.g., Top-right (55% W × 45% H) | major | establishing |
| e.g., Top-left (45% W × 45% H) | major | peak |
| e.g., Bottom full-width (100% W × 55% H) | major | aftermath |
| e.g., Bottom-right inset (22% W × 20% H) | insert | detail |

- **Panel hierarchy:** largest panel = ___ because it contains ___ (the decisive story beat).
- **Page rhythm:** e.g., quiet → explosive → quiet | wide → close → wide | setup → escalation → punchline.

### Inserts (0–2, T18)
| Insert cue (position + %) | Detail shown | Storytelling question it answers |
| --- | --- | --- |
| | | |
| | | |

> An insert must answer a storytelling question. Do not add inserts for decoration.

---

## [Position cue, e.g., Top-right (55% W × 45% H)]

### Beat & Visual Intention (VD)
- **Beat role (optional):** e.g., setup / peak / aftermath / reveal
- **Transition in (optional):** e.g., moment-to-moment / action-to-action / subject-to-subject / scene-to-scene / aspect-to-aspect
- **Silent (ma) pause:** yes | no
- **Visual intention:**

### Scene (not attached to characters)
- **Visible environment, set pieces, background objects:**
- **Broader setting anchor (only if distinct from the above):**

### Camera Plan (VD) — camera only, no scene details
- **Viewpoint:**
- **Angle:**
- **Height:**
- **Shot distance:**
- **Lens:** 24mm | 35mm | 50mm | 85mm
- **Perspective:**
- **Crop:**
- **Screen direction:**
- **Focal priority:**
- **Approved effects:**

### Exact Frozen Instant Declaration (SB)
> One photographable instant. Zero process language (no "then", "starts to", "after").

### Characters Present Only
> Anti-element-mixing list: only these characters and objects may appear in this panel.
- Characters:
- Objects / props:

### Spatial Anchor Order
> When one figure supports another, list the supporting figure completely first, regardless of reading order.
1.
2.

### Character Physical Inventory
Repeat per character, in Spatial Anchor Order.

#### [Character]
- **Torso lean / facing:**
- **Head direction:**
- **Eyeline:**
- **Limb count check:** arms __ / hands __ / legs __ (expected 2/2/2)
- **Weight / support:**
- **Hands:** left — (visible? open/gripping? object? contact?) ; right — (visible? open/gripping? object? contact?)
- **Exact contacts:** whose + body part/object + contacts + location
- **Present-state clothes / props:** (from `continuity-locks.md`, visible geometry)
- **Expression level:** (e.g., embarrassment level, blush + tears)

### Speech Bubble Ownership & No-Go Zones
| speaker | text (≤6 words) | tail_anchor | reading_order | no_go_boxes (faces / key hands) |
| --- | --- | --- | --- | --- |
| | | | 1 | |

- **Silent:** false (set `true` and leave the table empty if the panel has no dialogue; blank bubbles are allowed if lettering is added later)

### Continuity From Previous Panel
- **Changed:**
- **Unchanged (carried locks, restated in full in the prompt):**
- **Crop visibility check:** which locked details are inside the crop
- **Contact visibility check:** is every exact contact visible from this camera angle? yes | no — if no, note the fix

---

## [Next position cue]

(Copy the panel sections above.)

---

## QC Audit & Retake Verdict (non-numeric)

No numerical quality scores. Record pass/fail per check, then describe findings in words.

| Check | [cue 1] | [cue 2] | [cue 3] |
| --- | --- | --- | --- |
| Extra limbs / hands | | | |
| Clothing layer drift | | | |
| Facing / contacts / support | | | |
| Expression mismatch | | | |
| Speech bubble ownership / placement | | | |
| Proportion drift | | | |
| Element mixing across panels | | | |
| Scene details in Camera | | | |
| Panel positions / % match Page Map | | | |
| Soft conflicts | | | |

- **Strengths:**
- **Likely failure modes:**
- **Recommended fixes:**
- **Verdict:** ACCEPT | RETAKE | RE-PLAN
- **Corrective Field:** (the single field to change, dependency-limited)
