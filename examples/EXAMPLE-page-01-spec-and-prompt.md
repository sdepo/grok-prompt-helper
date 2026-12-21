# Example — Page 01 Spec and Prompt (filled)

**Framework Version:** v2.2-candidate · **Project Version:** v0.1 (example)
**Opt-in module enabled:** no
**Purpose:** a concise, filled-in multi-panel flow plus one dependency-limited correction, written to obey the v2.2-candidate runtime kernel (`SKILL.md`). Text example only; no image has been generated or tested yet. Blank masters keep their `TEMPLATE-` prefix in `project/panel-specs/` and `project/prompts/`.

**Manuscript excerpt (source for the `Beats:` quotes):**

> On a rainy night, adult courier Mara arrives at adult mechanic Juno's garage carrying a dented metal case. Juno opens the dented metal case on the workbench while Mara watches. Both look down into the open case, and Juno asks, "Where did you find this?" Inside is a brass compass.

Both characters are adults. Step 0 cast locks are set below.

---

## 1. Visual Bible excerpts

```
Style: clean manga linework, black ink, screentone shading, muted blue-gray palette with warm amber accents
```

**Mara — Permanent Identity (verbatim anchor)**
```
Character: Mara, adult woman, late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build
```
Default Scene Wardrobe (fallback only): `Clothes: mustard-yellow rain jacket zipped to the chin, black cargo pants, brown lace-up boots`

**Juno — Permanent Identity (verbatim anchor)**
```
Character: Juno, adult man, early 30s, shaved head, short dark beard, brown eyes, tall broad-shouldered adult build
```
Default Scene Wardrobe (fallback only): `Clothes: navy mechanic coveralls with sleeves rolled to the elbows, gray t-shirt, black work boots`

Relative height lock (when Mara and Juno both present): Mara's eyes are level with Juno's shoulder → `Pose:`.

## 2. Continuity Locks excerpt

**Panel ID Registry** (position cues live in the Page Map below)

| Panel ID | Sequence | Role |
| --- | --- | --- |
| P01-A | 1 | major — arrival |
| P01-B | 2 | major — case opened (active mid-state) |
| P01-C | 3 | major — reaction |
| P01-D | 4 | overlapping insert — compass detail |

**Persistent state** (complete wardrobe stored here, with directional tags; the prompt keeps only what each panel's camera can see)

- **Mara — Applies from P01-A · Applies through P01-A:** mustard-yellow rain jacket zipped to the chin, hood (back) resting flat against her upper back, rain droplets on the shoulders; black cargo pants; brown lace-up boots. Persistent prop: dented metal case carried by its handle in her left hand.
- **Mara — Applies from P01-B · Applies through P01-C:** mustard-yellow rain jacket zipped to the chin, hood (back) resting flat against her upper back, black cargo pants, brown lace-up boots; rain droplets on the shoulders. Persistent prop: none carried (the dented metal case now rests on the workbench).
- **Juno — Applies from P01-A · Applies through P01-C:** default (fallback) — navy mechanic coveralls with sleeves rolled to the elbows, gray t-shirt, black work boots. No wardrobe change on this page, so one range covers it.

Mara's range closes at P01-A because her persistent prop changes at P01-B (she hands the case over). Transient hand and contact changes are tracked per panel in the spec, not inside ranges.

**Per-Panel State Delta Log**

| Panel ID | Character | Scope | Changed | New visible geometry |
| --- | --- | --- | --- | --- |
| P01-A | Mara | persistent (page-start) | page-start | carrying the dented metal case |
| P01-B | Mara | persistent | case handed over | case rests on the workbench; Mara carries nothing |
| P01-B | Juno | persistent (page-start) | page-start | default coveralls |

## 3. Panel Spec excerpt (Page Map)

- **Story-beat density:** 3 beats (arrival, case opened, reaction + compass detail) → 1 page; no multi-page split needed.
- **Page type:** story page

- **Orientation:** portrait · **Reading direction:** left-to-right
- **Panel count:** 4 (3 major + 1 overlapping insert) — within the 3–4 default
- **Gutters:** narrow white gutters; panels sized below 100% so gutters remain
- **Shot variety:** P01-A low-angle three-quarter wide → P01-B eye-level over-the-shoulder medium → P01-C high-angle wide from the side → P01-D overhead extreme close-up. Zero medium front-facing / straight-on panels (cap is 1).
- **Locked set geometry:** garage interior — open doorway on the left wall, workbench along the back wall to the right of the doorway, pegboard above the workbench → restated in each panel's `Scene:`.

| Panel ID | Cue | Manuscript beat | Frozen instant | Camera visibility (omitted) | Spatial Anchor Order |
| --- | --- | --- | --- | --- | --- |
| P01-A | Top-left (48% W × 46% H) | "Mara arrives at adult mechanic Juno's garage" | Mara stands in the open garage doorway, rain behind her | Mara's hood (back): rear detail not visible from the front three-quarter view | Mara only |
| P01-B | Top-right (48% W × 46% H) | "Juno opens the dented metal case" | Juno's right hand lifting the lid halfway open | Mara's hood (back); Juno's and Mara's boots (crop at waists) | Juno (acting on case), then Mara |
| P01-C | Bottom full-width (96% W × 50% H) | "Both look down into the open case" | Both look down into the open case | Mara's hood (back); lower garments (crop at bench top) | Juno (left), Mara (right) |
| P01-D | Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of P01-C) | "Inside is a brass compass" | Close detail of the brass compass in the case | none (object) | none (object) |

Insert P01-D answers: "What is inside the case?" It overlaps P01-C's bottom-right corner; no faces, key hands, or bubbles sit in that corner.

**Transient per-panel state (panel spec)**

| Panel ID | Character | Hands / contacts | Expression, gaze |
| --- | --- | --- | --- |
| P01-A | Mara | left hand gripping the case handle at her left side; right hand relaxed at her right side | alert, gaze straight ahead into the garage |
| P01-B | Juno | left hand flat on the case base; right hand lifting the lid halfway open | focused, gaze down into the case |
| P01-B | Mara | both hands empty, relaxed at her sides | curious, gaze down into the case |
| P01-C | Juno | both hands resting on the near edge of the open case, left of center | surprised, eyebrows raised, gaze down into the case |
| P01-C | Mara | both hands clasped together in front of her waist, left of the panel center | wary, gaze down into the case |
| P01-D | — | none (object) | N/A (object-only insert) |

## 4. Final copy-ready fence (v2.2-candidate grammar: `Camera:` before `Scene:`)

Pre-Fence Evidence Header (outside the fence, printed first):

```text
Mode: Multi-Panel | Panels: 4/4 (4 distinct Camera: blocks)
Beats: P1 "Mara arrives at adult mechanic Juno's garage" → Mara stands in the open doorway · P2 "Juno opens the dented metal case" → Juno's hand lifts the lid halfway · P3 "Both look down into the open case" → both lean over the open case · P4 "Inside is a brass compass" → compass close-up in the case
Shots: P1 low-angle three-quarter wide shot, 24mm, framed from head to boots · P2 eye-level over-the-shoulder medium shot from behind Mara, 50mm, framed from heads to waists · P3 high-angle wide shot from the side, 35mm, framed from heads to the bench top · P4 overhead extreme close-up, 85mm, tight crop on the compass
Omitted (crop/angle/occlusion): P1 Mara hood (back, angle); P2 Mara hood (back, angle), boots of Juno and Mara (crop); P3 Mara hood (back, angle), lower garments (crop); P4 none | Scales: dented metal case = Mara's forearm length; compass = palm-sized
```

```text
Style: clean manga linework, black ink, screentone shading, muted blue-gray palette with warm amber accents
Portrait page | Reading order: left-to-right | Top-left (48% W × 46% H) | Top-right (48% W × 46% H) | Bottom full-width (96% W × 50% H) | Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of the bottom panel) | narrow white gutters between panels

Top-left (48% W × 46% H)
Camera: low-angle three-quarter wide shot, 24mm, framed from head to boots
Scene: open garage doorway, rain streaks falling outside, wet concrete threshold
Character: Mara, adult woman, late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build
Clothes: mustard-yellow rain jacket zipped to the chin, rain droplets on the shoulders, black cargo pants, brown lace-up boots
Hands: left hand gripping the metal case handle at her left side; right hand relaxed at her right side
Expression: eyes wide and steady, brows level, lips closed, gaze straight ahead into the garage
Pose: standing centered in the doorway, torso angled three-quarters toward the right, shoulders level, weight evenly on both feet, legs straight and slightly apart
Atmosphere: cold blue night light outside, warm amber light spilling from inside the garage

Top-right (48% W × 46% H)
Camera: eye-level over-the-shoulder medium shot from behind Mara, 50mm, framed from heads to waists
Scene: cluttered garage workbench, pegboard of wrenches on the wall behind, dented metal case on the bench with its lid raised halfway
Character: Juno, adult man, early 30s, shaved head, short dark beard, brown eyes, tall broad-shouldered adult build
Clothes: navy mechanic coveralls with sleeves rolled to the elbows, gray t-shirt
Hands: left hand flat on the case base; right hand lifting the lid halfway open
Expression: brows lowered and drawn together, eyes narrowed, mouth closed, gaze down into the case
Pose: standing on the left side of the frame, torso leaning slightly forward over the bench, shoulders rounded forward, weight on both legs
Character: Mara, adult woman, late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build
Clothes: mustard-yellow rain jacket zipped to the chin
Hands: both hands empty, relaxed at her sides
Expression: eyebrows raised, eyes wide, lips slightly parted, gaze down into the case
Pose: foreground right, seen from behind her right shoulder, torso turned toward the bench, her eyes level with Juno's shoulder
Atmosphere: warm amber work-lamp light from above, faint blue window light

Bottom full-width (96% W × 50% H)
Camera: high-angle wide shot from the side, 35mm, framed from heads to the bench top
Scene: open dented metal case on the workbench between the two figures, dark foam lining, empty bench surface in the bottom-right corner of the panel
Character: Juno, adult man, early 30s, shaved head, short dark beard, brown eyes, tall broad-shouldered adult build
Clothes: navy mechanic coveralls with sleeves rolled to the elbows, gray t-shirt
Hands: both hands resting on the near edge of the open case, left of center
Expression: eyebrows raised high, eyes wide, mouth open, gaze down into the case
Dialogue: "Where did you find this?" — tail to Juno, upper left, clear of faces
Pose: standing on the left side of the frame, torso leaning over the bench, shoulders forward, weight on both legs
Character: Mara, adult woman, late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build
Clothes: mustard-yellow rain jacket zipped to the chin
Hands: both hands empty, clasped together in front of her waist, left of the panel center
Expression: brows drawn together, eyes narrowed, lips pressed tight, gaze down into the case
Pose: standing in the center-right of the frame beside Juno, shoulders slightly raised, torso angled toward the case, her eyes level with Juno's shoulder, both figures and their hands left of the bottom-right corner
Atmosphere: warm amber work-lamp light, soft shadows under the bench

Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of the bottom panel)
Camera: overhead extreme close-up, 85mm, tight crop on the compass
Scene: dark foam lining inside the metal case, a palm-sized round brass compass with a cracked glass face resting in a cut-out slot
Atmosphere: warm amber highlight on the brass
```

## 5. Dependency-Limited Correction walkthrough

**User correction (after generation):** "In the top-right panel, Juno's left hand should be holding a flashlight, not resting on the case."

**Scope declaration:** the user named only the top-right panel, so the scope is **panel-only (P01-B)** unless the user confirms it is a persistent story change. If it were persistent, Juno would carry the flashlight from P01-B onward, and every later panel where his left hand is visible would be updated through new ranges.

| Step | What happens |
| --- | --- |
| 1. Identify the corrected fact | Juno's left hand @ P01-B holds a flashlight. |
| 2. Declare scope | **Panel-only (P01-B)** — the user named one panel. Ask the user only if the wording suggests the flashlight stays in later panels. |
| 3. Find direct dependencies | Juno's `Hands:` in P01-B (left hand). The case base loses his left hand as support → the case rests flat on the bench (already true in `Scene:`: "dented metal case on the bench"). The flashlight is held, so it is attached to the character and belongs in `Hands:`, not `Scene:`. |
| 4. Adjacent-panel continuity check | **P01-A (previous):** Mara is alone in the doorway; Juno is not present → no change. **P01-C (next):** Juno's hands rest on the near edge of the open case and no flashlight is visible. Because the scope is panel-only, P01-C stays as approved; the log records that this was checked, not assumed. If the user had declared the change persistent, P01-C would be updated to show the flashlight where Juno's hand is visible. |
| 5. `Atmosphere:` lighting dependency check | The flashlight beam adds a light source. **P01-B:** add the beam's visible light to P01-B `Atmosphere:` → `warm amber work-lamp light from above, faint blue window light, narrow white flashlight beam lighting the inside of the case`. **P01-C:** panel-only scope, so its lighting stays as approved. **P01-D:** the insert shows the compass under the work-lamp; no change under panel-only scope. |
| 6. Update locks | Add a State Delta Log row: `P01-B \| Juno \| panel-only \| left hand (transient, corrected in spec) \| left hand gripping a black flashlight, beam angled into the case \| adjacent P01-A/P01-C checked; P01-B Atmosphere updated for beam`. No persistent range opens or closes, because hands are transient and the scope is panel-only. Bump the project lock version. |
| 7. Update spec | P01-B Character Physical Inventory for Juno: left hand gripping flashlight; P01-B light includes the beam. P01-A, P01-C, P01-D unchanged. |
| 8. Update prompt | Change P01-B Juno's `Hands:` line to `Hands: left hand gripping a black flashlight, beam angled into the case; right hand lifting the lid halfway open`, and P01-B `Atmosphere:` to include `narrow white flashlight beam lighting the inside of the case`. Every other line in every panel stays byte-identical. |
| 9. Retake | Regenerate the page; if only P01-B fails or the layout drifts, use the single-panel fallback fence for P01-B and composite. |

**Changed:** P01-B → Juno → `Hands:` (primary field); P01-B → `Atmosphere:` (lighting dependency of the beam).

**Locked / unchanged:** `Style:`, layout header, all of P01-A, P01-C, P01-D, Mara's blocks in P01-B, Juno's identity, clothes, expression, gaze, pose, and camera in P01-B.

**Corrected P01-B Juno block and panel lighting (only the Hands and Atmosphere lines differ):**
```text
Character: Juno, adult man, early 30s, shaved head, short dark beard, brown eyes, tall broad-shouldered adult build
Clothes: navy mechanic coveralls with sleeves rolled to the elbows, gray t-shirt
Hands: left hand gripping a black flashlight, beam angled into the case; right hand lifting the lid halfway open
Expression: brows lowered and drawn together, eyes narrowed, mouth closed, gaze down into the case
Pose: standing on the left side of the frame, torso leaning slightly forward over the bench, shoulders rounded forward, weight on both legs
...
Atmosphere: warm amber work-lamp light from above, faint blue window light, narrow white flashlight beam lighting the inside of the case
```

## 6. Main Handoff Notes (outside the fence)

- `[Assumed — confirm]` Mara's rain jacket is mustard-yellow (color not specified by the user).
- `[Assumed — confirm]` Mara keeps the hood down against her upper back in every panel (rear detail, drawn only when a panel shows her back).
- `[Assumed — confirm]` The workbench sits along the back wall, to the right of the doorway.
- `[Suggested dialogue — revise/drop?]` none added beyond the manuscript line "Where did you find this?"

## 7. Generation Log (live-test format)

| Date | Page / Panel ID | Mode | Model/Version | Aspect Ratio | Variant ID | Prompt Char Count | Lock Version | Bible Version | Post-Gen Verdict | Retakes / Composite? | Status/Retake Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | Page 01 | fresh | | 2:3 portrait | baseline | | v0.1 | v0.1 | | | not yet generated |
