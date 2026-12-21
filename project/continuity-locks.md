# Continuity Locks

**Owner:** Storyboard & Continuity (SB)
**Lock Version:** v1.1.0
**Reference:** `reference/visual-director-template-pack.md` (T20 Continuation, T21 Correction, Clothing State Rule, Hands Rule, Physical Contact Rule)

> Single source of truth for present state. Every user correction is recorded here as a delta and bumps the lock version. Panel specs and prompts reference the lock version they were built from.

## Version History

| Date | Version | Change | Rationale |
| --- | --- | --- | --- |
| | v1.0.0 | Initial locks | Baseline |
| | v1.1.0 | Added reference-image PRESERVE / CHANGE block; clothing as visible geometry; contact and hands formats | Approved Manga Pack upgrades |

## Reference-Image Continuation / Correction (T20 / T21)

Use when the user supplies an image to continue from (T20) or correct (T21). Record what stays and what changes; everything not listed under CHANGE is preserved.

- **Mode:** continuation (T20) | correction (T21)
- **Source image:** (name / link / page-panel)

| PRESERVE unchanged (T20) / KEEP unchanged (T21) | CHANGE (only these) |
| --- | --- |
| Facial identity, apparent age | |
| Hair shape / color | |
| Body proportions | |
| Visible outfit construction / colors (unless the story changes them) | |
| Recurring accessories | |
| Environment architecture | |
| Palette, rendering style, lighting direction | |

- **Final state (T21):** describe the corrected image positively and literally, e.g., "her right hand rests flat against the tabletop, all five fingers visible and naturally separated" — never just "fix the hand".
- **New frozen scene (T20):** describe the next beat in full; do not redesign unrequested features.

## Active Character Present-State Blocks

Repeat this block for each active character. State the current panel or scene these locks apply to.

### [Character name] — applies from: [page/panel]

#### Wardrobe Layer Progression State (visible geometry)
Describe the current visible shape of each layer, not the action that changed it: "jacket open, both front panels hanging beside the torso", "sleeves rolled to the elbows". Include only layers visible in the crop.

| Layer | Present state (visible geometry) |
| --- | --- |
| Outer layer | (worn / open / removed / torn / displaced — describe how it sits) |
| Upper garment | |
| Lower garment (e.g., skirt / pants) | |
| Undergarments | (only if visible) |
| Shoes / legwear | |
| Accessories | |
| Damage or displacement | |

#### Skin Marks & Direct Visual Targets
- Blush level:
- Tears level:
- Reddened / pinkened marks (location, intensity):
- Other marks:

#### Anatomy Visibility Flags
| Region | Visible / Hidden / Off-frame | Reason (crop, clothing, occlusion) |
| --- | --- | --- |
| | | |

#### Hands & Active Props
| Hand (L / R) | Visible? | Open / closed / gripping | Object | Contact point / location relative to torso |
| --- | --- | --- | --- | --- |
| Left | | | | |
| Right | | | | |

#### Physical Contacts, Support Surface & Elevated Support
Write each contact as **whose + body part/object + contacts + location**, e.g., "his left palm against her right shoulder", "her right boot planted on the overturned chair seat".

| Contact (whose + body part/object + contacts + location) | Visible from camera? |
| --- | --- |
| | |

- **Support surface:** (ground / seat / held by / leaning on)
- **Elevated support status:** grounded | elevated, supported by ___
- **Weight distribution:**
- **Furniture/props rule:** never insert furniture or new support props without user authorization.

#### Approved Secondary Locks
| Lock | Approved by | PF compatibility | SB compatibility |
| --- | --- | --- | --- |
| | user | OK / conflict | OK / conflict |

## Limb Count Reference
| Character | Arms | Hands | Legs | Notes |
| --- | --- | --- | --- | --- |
| | 2 | 2 | 2 | flag any extra or missing limb |
