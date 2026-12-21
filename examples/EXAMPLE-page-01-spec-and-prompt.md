# Example — Page 01 Spec and Prompt (filled)

**Framework Version:** v2.0 · **Project Version:** v0.1 (example)
**Purpose:** a concise, filled-in multi-panel flow plus one dependency-limited correction. Text example only; no image has been generated or tested yet. Blank masters keep their `TEMPLATE-` prefix in `project/panel-specs/` and `project/prompts/`.

**Scene:** On a rainy night, adult courier Mara arrives at adult mechanic Juno's garage with a dented metal case. Juno opens the case; inside is a brass compass, shown in an overlapping insert. Both characters are adults.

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

**Panel ID Registry**

| Panel ID | Position cue | Role |
| --- | --- | --- |
| P01-A | Top-left (48% W × 46% H) | major — arrival |
| P01-B | Top-right (48% W × 46% H) | major — case opened |
| P01-C | Bottom full-width (96% W × 50% H) | major — reaction |
| P01-D | Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of P01-C) | overlapping insert — compass detail |

**Present state**
- Mara — Applies from P01-A · Applies through P01-C: rain jacket zipped, hood resting flat against her upper back, rain droplets on the shoulders; black cargo pants; brown boots. Left hand: gripping the case handle at her side (P01-A); both hands empty from P01-B on.
- Juno — Applies from P01-A · Applies through P01-C: default coveralls. P01-B onward: both hands on the open case lid and base.

**Per-Panel State Delta Log**

| Panel ID | Character | Changed | New visible geometry |
| --- | --- | --- | --- |
| P01-A | Mara | page-start | left hand gripping the dented metal case handle at her left side |
| P01-B | Mara | case handed over | both hands empty, arms relaxed at her sides; case on the workbench |
| P01-B | Juno | opens case | left hand on the case base, right hand lifting the lid open |
| P01-C | Mara, Juno | expressions | Mara: wary; Juno: surprised |

## 3. Panel Spec excerpt (Page Map)

- **Orientation:** portrait · **Reading direction:** left-to-right
- **Panel count:** 4 (3 major + 1 overlapping insert) — within the 3–4 default
- **Gutters:** narrow white gutters; panels sized below 100% so gutters remain

| Panel ID | Cue | Frozen instant | Spatial Anchor Order |
| --- | --- | --- | --- |
| P01-A | Top-left (48% W × 46% H) | Mara stands in the open garage doorway, rain behind her | Mara only |
| P01-B | Top-right (48% W × 46% H) | Juno lifts the case lid at the workbench; Mara stands beside him | Juno (acting on case), then Mara |
| P01-C | Bottom full-width (96% W × 50% H) | Both look down into the open case | Juno (left), Mara (right) |
| P01-D | Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of P01-C) | Close detail of the brass compass in the case | none (object) |

Insert P01-D answers: "What is inside the case?" It overlaps P01-C's bottom-right corner; no faces, key hands, or bubbles sit in that corner.

## 4. Final copy-ready fence (v2 grammar)

```text
Style: clean manga linework, black ink, screentone shading, muted blue-gray palette with warm amber accents
[Portrait page | Reading order: left-to-right | Top-left (48% W × 46% H) | Top-right (48% W × 46% H) | Bottom full-width (96% W × 50% H) | Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of the bottom panel) | narrow white gutters between panels]

Top-left (48% W × 46% H)
Scene: open garage doorway, rain streaks falling outside, wet concrete threshold, dented rectangular metal case
Character: Mara, adult woman, late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build
Clothes: mustard-yellow rain jacket zipped to the chin, hood resting flat against her upper back, rain droplets on the shoulders, black cargo pants, brown lace-up boots
Hands: left hand gripping the metal case handle at her left side; right hand relaxed at her right side
Expression: alert, gaze straight ahead into the garage
Pose: standing centered in the doorway, torso facing forward, weight on both feet
Camera: eye-level medium-wide shot, 35mm, straight-on perspective, framed from head to boots
Atmosphere: cold blue night light outside, warm amber light spilling from inside the garage

Top-right (48% W × 46% H)
Scene: cluttered garage workbench, pegboard of wrenches on the wall behind, dented metal case on the bench with its lid raised
Character: Juno, adult man, early 30s, shaved head, short dark beard, brown eyes, tall broad-shouldered adult build
Clothes: navy mechanic coveralls with sleeves rolled to the elbows, gray t-shirt, black work boots
Hands: left hand flat on the case base; right hand lifting the lid open
Expression: focused, gaze down into the case
Pose: standing on the left side of the frame, leaning slightly forward over the bench
Character: Mara, adult woman, late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build, her eyes level with Juno's shoulder
Clothes: mustard-yellow rain jacket zipped to the chin, hood resting flat against her upper back, black cargo pants
Hands: both hands empty, relaxed at her sides
Expression: curious, gaze down into the case
Pose: standing on the right side of the frame beside Juno, torso turned toward the bench
Camera: eye-level medium shot, 50mm, slight three-quarter perspective, framed from heads to waists
Atmosphere: warm amber work-lamp light from above, faint blue window light

Bottom full-width (96% W × 50% H)
Scene: open dented metal case on the workbench between the two figures, dark foam lining, bottom-right corner of the panel kept clear of faces and hands
Character: Juno, adult man, early 30s, shaved head, short dark beard, brown eyes, tall broad-shouldered adult build
Clothes: navy mechanic coveralls with sleeves rolled to the elbows, gray t-shirt
Hands: both hands resting on the edges of the open case
Expression: surprised, eyebrows raised, gaze down into the case
Pose: standing on the left side of the frame, leaning over the bench
Character: Mara, adult woman, late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build, her eyes level with Juno's shoulder
Clothes: mustard-yellow rain jacket zipped to the chin, hood resting flat against her upper back
Hands: both hands empty, fingers resting on the bench edge
Expression: wary, level 1 blush, gaze down into the case
Pose: standing on the right side of the frame, shoulders slightly raised
Dialogue: "Where did you find this?" — tail to Mara, upper right, clear of faces
Camera: slightly high angle medium-wide shot, 35mm, framed from heads to the bench top
Atmosphere: warm amber work-lamp light, soft shadows under the bench

Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of the bottom panel)
Scene: dark foam lining inside the metal case, a round brass compass with a cracked glass face resting in a cut-out slot
Camera: overhead extreme close-up, 85mm, tight crop on the compass
Atmosphere: warm amber highlight on the brass
```

## 5. Dependency-Limited Correction walkthrough

**User correction (after generation):** "In the top-right panel, Juno's left hand should be holding a flashlight, not resting on the case."

| Step | What happens |
| --- | --- |
| 1. Identify the corrected fact | Juno's left hand @ P01-B holds a flashlight. |
| 2. Find dependencies | Juno's `Hands:` in P01-B (left hand); the case base needs a new support because his left hand no longer holds it → case rests flat on the bench; add the flashlight to P01-B `Scene:` only if it is set down (it is not). Later panels: check whether Juno holds the flashlight in P01-C — the user did not say so, so P01-C stays as approved. |
| 3. Update locks | Add a State Delta Log row: `P01-B | Juno | left hand | left hand gripping a black flashlight, beam angled into the case`; close nothing else. Bump project lock version. |
| 4. Update spec | P01-B Character Physical Inventory for Juno: left hand gripping flashlight. P01-A, P01-C, P01-D unchanged. |
| 5. Update prompt | Change only P01-B Juno's `Hands:` line to `Hands: left hand gripping a black flashlight, beam angled into the case; right hand lifting the lid open`. Every other line in every panel stays byte-identical. |
| 6. Retake | Regenerate the page; if only P01-B fails or the layout drifts, use the single-panel fallback fence for P01-B and composite. |

**Changed:** P01-B → Juno → `Hands:` (primary field).
**Locked / unchanged:** `Style:`, layout header, all of P01-A, P01-C, P01-D, Mara's blocks in P01-B, Juno's identity, clothes, expression, gaze, pose, and camera in P01-B.

**Corrected P01-B Juno block (only the Hands line differs):**
```text
Character: Juno, adult man, early 30s, shaved head, short dark beard, brown eyes, tall broad-shouldered adult build
Clothes: navy mechanic coveralls with sleeves rolled to the elbows, gray t-shirt, black work boots
Hands: left hand gripping a black flashlight, beam angled into the case; right hand lifting the lid open
Expression: focused, gaze down into the case
Pose: standing on the left side of the frame, leaning slightly forward over the bench
```
