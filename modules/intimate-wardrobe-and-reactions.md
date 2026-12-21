# Opt-in Module — Intimate Wardrobe & Reactions

**Framework Version:** v2.0
**Status:** opt-in. Load this module only when the user requests intimate, reaction-heavy, or restraint content. Ordinary action, comedy, or drama projects use the core files without these fields.
**Owners:** Storyboard & Continuity (SB) records the state; Visual Director (VD) approves visibility/intent; Prompt-Format (PF) places it in the fence.

## Prerequisite — mandatory adult framing

Every character referenced by this module must carry explicit adult-status framing in `project/visual-bible.md` (e.g., "adult woman, late 20s"), and that adult status is repeated in every prompt that shows the character, including inserts. If adult status is missing, stop and ask the user before using this module. Builds and proportions are phrased as adult builds.

## 1. Blush / Tears Scales (SB)

| Level | Blush (visible geometry) | Tears (visible geometry) |
| --- | --- | --- |
| 0 | no blush | dry eyes |
| 1 | faint pink across the cheeks | glistening eyes |
| 2 | clear red blush across cheeks and nose bridge | tears welling along the lower lids |
| 3 | deep blush spreading to ears and neck | tears running down the cheeks |

Fence placement: `Expression:` (e.g., `Expression: embarrassed, level 2 blush across cheeks and nose bridge, gaze down to the left`).

## 2. Skin Marks / Pinkening (SB)

Describe marks as present visible state: location, intensity, shape. E.g., "faint pinkened skin across the upper arm".

| Character @ Panel ID | Mark location | Intensity | Visible in crop? |
| --- | --- | --- | --- |
| | | | |

Fence placement: visible skin in `Character:`, or `Clothes:` only when the mark is on a garment.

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

Fence placement: `Clothes:`, sourced from this module's table for that Panel ID.

## 5. T12 — Restraint / Capture Checks

When using T12 from the reference pack:
- [ ] Every restraint is a visible contact: whose + body part/object + contacts + location (e.g., "the metal cuff encircling her left wrist").
- [ ] Support and weight are explicit; no floating bodies.
- [ ] Limb count verified (2/2/2 unless the story says otherwise).
- [ ] Adult status explicit for every character.
- [ ] T12 output compiled into the authoritative v2 field order (`Style → Scene → Characters → Camera → Location → Atmosphere`).

## QC additions (non-numeric)
Add to the page spec's Pre-Gen and Post-Gen QC tables when this module is enabled: blush/tears level matches lock; skin marks match lock; visible undergarment state matches lock; anatomy visibility matches crop.
