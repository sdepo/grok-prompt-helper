# Continuity Locks

**Owner:** Storyboard & Continuity (SB)
**Framework Version:** v2.0 · **Project Lock Version:** v0.1 (template)
**Reference:** `reference/visual-director-template-pack.md` (T20 Continuation, T21 Correction, Clothing State Rule, Hands Rule, Physical Contact Rule) — planning reference only

> Single source of truth for present state, including `Clothes:` in every prompt. Every user correction is recorded here as a delta and bumps the project lock version. Panel specs and prompts reference the lock version and Panel IDs they were built from.

## Version History

| Date | Version | Change | Rationale |
| --- | --- | --- | --- |
| | Project v0.1 | Initial locks (framework v1.x content) | Baseline |
| | Project v0.1 · Framework v2.0 | Stable Panel IDs; Applies from / through ranges; Per-Panel State Delta Log; intimate/reaction fields moved to opt-in module; framework and project versions separated | Round 1 reviews (ChatGPT, Gemini, Claude) |

## Panel ID Registry

Every panel gets a stable ID `P<page>-<letter>` in reading order. IDs never change, even if a position cue changes.

| Panel ID | Page | Position cue (position + %) | Role |
| --- | --- | --- | --- |
| P01-A | 01 | | major |
| P01-B | 01 | | major |
| P01-C | 01 | | major |
| P01-D | 01 | | overlapping insert (optional) |

## Reference-Image Continuation / Correction (T20 / T21)

Use when the user supplies an image to continue from (T20) or correct (T21). Record what stays and what changes; everything not listed under CHANGE is preserved.

- **Mode:** continuation (T20) | correction (T21)
- **Source image:** (name / link / Panel ID)

| PRESERVE unchanged (T20) / KEEP unchanged (T21) | CHANGE (only these) |
| --- | --- |
| Facial identity, adult status, apparent age | |
| Hair shape / color | |
| Body proportions | |
| Visible outfit construction / colors (unless the story changes them) | |
| Recurring accessories | |
| Environment architecture | |
| Palette, rendering style, lighting direction | |

- **Final state (T21):** describe the corrected image positively and literally, e.g., "her right hand rests flat against the tabletop, all five fingers visible and naturally separated" — never just "fix the hand".
- **New frozen scene (T20):** describe the next beat in full; do not redesign unrequested features.

## Active Character Present-State Blocks

Repeat this block for each active character and each state range. Close a range with **Applies through** when the state changes, and open a new block; never overwrite an earlier range, so earlier panels stay regenerable.

### [Character name] — Applies from: [Panel ID] · Applies through: [Panel ID or "open"]

#### Wardrobe Layer Progression State (visible geometry)
Describe the current visible shape of each layer, not the action that changed it: "jacket open, both front panels hanging beside the torso", "sleeves rolled to the elbows". Include only layers visible in the crop. If the wardrobe is unchanged from the Default Scene Wardrobe in `visual-bible.md`, write "default (fallback)".

| Layer | Present state (visible geometry) |
| --- | --- |
| Outer layer | (worn / open / removed / torn / displaced — describe how it sits) |
| Upper garment | |
| Lower garment (e.g., skirt / pants) | |
| Shoes / legwear | |
| Accessories | |
| Damage or displacement | |

> Undergarment layers, skin marks (blush/tears, pinkening), and anatomy visibility flags are tracked only when the opt-in module `modules/intimate-wardrobe-and-reactions.md` is enabled.

#### Head Direction & Eyeline
- **Head direction:**
- **Eyeline / gaze target:** → goes into the fence as `Expression: <facial expression>, gaze <direction/target>`
- **Expression:**

#### Hands & Active Props
| Hand (L / R) | Visible? | Open / closed / gripping | Object | Contact point / location relative to torso |
| --- | --- | --- | --- | --- |
| Left | | | | |
| Right | | | | |

#### Physical Contacts, Support Surface & Elevated Support
Write each contact as **whose + body part/object + contacts + location**, e.g., "his left palm against her right shoulder", "her right boot planted on the overturned chair seat".

| Contact (whose + body part/object + contacts + location) | Essential to the beat? | Visible from camera? |
| --- | --- | --- |
| | | |

- **Support surface:** (ground / seat / held by / leaning on)
- **Elevated support status:** grounded | elevated, supported by ___
- **Weight distribution:**
- **Furniture/props rule:** never insert furniture or new support props without user authorization.

#### Approved Secondary Locks
| Lock | Approved by | PF compatibility | SB compatibility |
| --- | --- | --- | --- |
| | user | OK / conflict | OK / conflict |

## Per-Panel State Delta Log

Lightweight ledger of every state change by Panel ID. To regenerate an earlier panel, start from the state range that covers its ID and apply only the deltas up to that ID.

| Panel ID | Character | Changed layer / hand / contact / gaze / mark | New visible geometry | Lock version | Date / rationale |
| --- | --- | --- | --- | --- | --- |
| P01-A | | (page-start state) | | | |
| P01-B | | | | | |
| P01-C | | | | | |

## Limb Count Reference
| Character | Arms | Hands | Legs | Notes |
| --- | --- | --- | --- | --- |
| | 2 | 2 | 2 | flag any extra or missing limb |
