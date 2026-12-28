# Opt-in Module — Intimate Wardrobe & Reactions

**Framework Version:** v2.4.7
**Status:** opt-in. Load this module only when the user requests intimate, reaction-heavy, or restraint content. Ordinary action, comedy, or drama projects use the core files without these fields.

## Storage rule — reusable schema only

This file holds **reusable instructions and blank schema only**. Track populated module state (blush/tears, skin marks, anatomy visibility, undergarment progression) per character and panel outside the fence in the chat's working notes (or in a project's `continuity-locks.md` when one exists), never by editing this shared `modules/` file. The tables below are blank forms for that tracking.

## Prerequisite — mandatory adult framing

The first time a character referenced by this module is named, its Step 0 `Character:` lock must carry `18+` or a concrete adult age (e.g., "18+ woman" or "26-year-old woman"; this prevents multiple false positives, and bare "adult" alone drifts younger), and that anchor is repeated in every prompt that shows the character, including inserts. If adult status is missing or unclear, stop and ask the user before using this module. Builds and proportions are phrased as mature adult builds.

## 1. Blush / Tears Scales (SB)

| Level | Blush (visible geometry) | Tears (visible geometry) |
| --- | --- | --- |
| 0 | no blush | dry eyes |
| 1 | faint pink across the cheeks | glistening eyes |
| 2 | clear red blush across cheeks and nose bridge | tears welling along the lower lids |
| 3 | deep red blush across cheeks and nose bridge, spreading to ears and neck | tears running down the cheeks |

Fence placement: `Expression:`, serialized as the **visible skin/face geometry text** from the table, never the raw level shorthand (e.g., `Expression: brows drawn together and raised at the inner ends, eyes averted downward, lips pressed together, clear red blush across cheeks and nose bridge, gaze down to the left` — not `level 2 blush`). Levels are internal tracking only.

Default cue mapping: match user intensity cues to the highest applicable level rather than hedging downward—for Blush: mild/slight → Level 1; embarrassed/flustered/blushing → Level 2; strong/deep embarrassment, mortification, humiliation, or beet red → Level 3 (apply the same ceiling-match rule independently to Tears for cues like sobbing or streaming). Scope the escalated level to that character and beat only, honor explicit user direction or faithful source detail first, and describe only visible regions.

## 2. Skin Marks / Pinkening (SB)

Describe marks as present visible state: location, intensity, shape. E.g., "faint pinkened skin across the upper arm".

| Character @ Panel ID | Mark location | Intensity | Visible in crop? |
| --- | --- | --- | --- |
| | | | |

Fence placement: temporary skin marks, redness, and imprints are transient state, so they go in `Pose:` (body marks) or `Expression:` (facial blush/marks), never in `Character:`, which stays the verbatim permanent identity lock; use `Clothes:` only when the mark is on a garment. Permanent identifying marks (scars, birthmarks) stay in the Step 0 `Character:` lock.

## 3. Anatomy Visibility Flags (SB)

| Character @ Panel ID | Region | Visible / Hidden / Off-frame | Reason (crop, clothing, occlusion) |
| --- | --- | --- | --- |
| | | | |

Only regions inside the crop are described; never invent off-frame anatomy.

## 4. Undergarment Progression (SB)

Track undergarment layers only when visible. Use visible geometry, not process language: "undershirt visible through the open jacket", not "jacket pulled open to show".

| Character | Applies from / through (Panel ID) | Undergarment layer | Present state (visible geometry) |
| --- | --- | --- | --- |
| | | | |

Fence placement: `Clothes:`, sourced from the populated undergarment table in the project's `continuity-locks.md` for that Panel ID.

## 4b. Present-State Geometry (Before → After) (SB / PF)

`Clothes:` records only where fabric visibly sits, bunches, or hangs in the frozen instant. Rewrite process/transition verbs into static visible geometry, then pair the pose with a frame-relative orientation anchor and a settled or peak-state contact (see core `Clothes:`, `Pose:`, and Rule 2).

| Before (process language) | After (`Clothes:` static visible geometry) | Pair with (`Pose:` / `Hands:`) |
| --- | --- | --- |
| lower garment pulled down / being pulled down | lower garment bunched and resting around the mid-thighs | `Pose:` bent forward, three-quarter view from behind, head turned toward frame left, hips raised |
| jacket being unzipped / pushed aside | jacket open down the front, both front panels hanging apart | `Hands:` fingers gripping the zipper pull at mid-chest (peak mid-state) or hand resting at the side (settled) |
| shirt sliding off the shoulder | shirt hanging loosely off one shoulder, collar resting against the upper arm | `Pose:` standing, torso angled toward frame right, head facing the camera |
| sleeves being pushed up | sleeves gathered in thick cuffs above the elbows | `Hands:` both forearms bare, hands relaxed at the sides |
| strap slipped off / yanked down | strap resting loosely against the upper arm, off the shoulder | settled contact: `Hands:` open palm resting flat against the opposite shoulder |

Static geometry participles (`cuffed`, `tucked`, `folded`, `fastened`, `bunched`, `gathered`) are fine; only transition/process wording is rewritten.

## 5. Restraint / Capture Checks

Restraint wrist geometry is owned by core `SKILL.md` Rule 7; apply it here:
- [ ] Every restraint is a visible contact: whose + body part/object + contacts + location (e.g., "the metal cuff encircling her left wrist").
- [ ] **Cuffed / bound wrists rule (Rule 7):** track both wrists, describe both visible hands/fingers in `Hands:`, and reframe if both wrists must read. Post-Gen QC checks "Missing hands on cuffed/bound wrists".
- [ ] Support and weight are explicit; no floating bodies.
- [ ] Limb count verified (2/2/2 unless the story says otherwise).
- [ ] Adult status explicit for every character.
- [ ] Restraint output compiled into the core field order (`Style:` → `Camera:` → `Scene:` → character blocks → `Location:` → `Atmosphere:`).

## QC additions (non-numeric)
Add to the page spec's Pre-Gen and Post-Gen QC tables when this module is enabled: blush/tears visible geometry matches lock; skin marks match lock; visible undergarment state matches lock; anatomy visibility matches crop; apparent age reads clearly adult.
