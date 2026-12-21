# Continuity Locks

**Owner:** Storyboard & Continuity (SB)
**Framework Version:** v2.2-candidate · **Project Lock Version:** v0.1 (template)
**Reference:** `reference/visual-director-template-pack.md` (T20 Continuation, T21 Correction, Clothing State Rule, Hands Rule, Physical Contact Rule) — planning reference only

> Single source of truth for **persistent story state**: wardrobe and layer progression, persistent marks, persistent props, persistent injuries. This includes `Clothes:` in every prompt. **Transient per-panel state** — hands, contacts, support for that instant, gaze/eyeline, expression — lives in the panel's section of `panel-specs/`. Every user correction is recorded here as a delta with its scope and bumps the project lock version. Panel specs and prompts reference the lock version and Panel IDs they were built from.

## Version History

| Date | Version | Change | Rationale |
| --- | --- | --- | --- |
| | Project v0.1 | Initial template locks | Baseline |

Framework-level changes are recorded in the git history and on Issue #1, not in this project table, so project copies start clean.

## State Ownership & Precedence

| Kind of state | Examples | Home | Keyed by |
| --- | --- | --- | --- |
| **Persistent story state** | wardrobe and layers, persistent props (a carried bag, a worn necklace), persistent marks, persistent injuries | `continuity-locks.md` (this file) | character + Applies from / Applies through range |
| **Transient per-panel state** | hands, grips, contacts, support in that instant, head direction, gaze/eyeline, expression | `panel-specs/` → Character Physical Inventory of that Panel ID | Panel ID |
| **Opt-in module state** (only if enabled) | blush/tears as visible skin geometry, skin marks, anatomy visibility, undergarments | this file, in the project's own copy (never in the shared `modules/` file) | character + range or Panel ID |

**Range precedence**
1. Each range block is a **complete snapshot** of the character's persistent state for the Panel IDs it covers, not a baseline that needs deltas applied.
2. Ranges for one character never overlap. When persistent state changes, close the current range with **Applies through** at the last Panel ID before the change, and open a new range at the Panel ID where the change starts.
3. To regenerate a panel, use the range that covers its Panel ID, then apply only **panel-only** corrections logged for that exact Panel ID.
4. A later correction for the same Panel ID and field supersedes the earlier fact.

**Correction scope (mandatory on every correction)**
- **Panel-only:** applies to the named Panel ID(s) only. Record it in the State Delta Log with scope `panel-only`. It never carries into adjacent panels.
- **Persistent:** a story change that continues. Close/open ranges from the first affected Panel ID and check every later panel in which the state is visible.
- Every correction also runs the **adjacent-panel continuity check** (previous and next panels) and the **`Atmosphere:` lighting dependency check** before it is applied.

## Panel ID Registry

Stable IDs. Position cues live only in the Page Map of `panel-specs/`, so they are not duplicated here. IDs never change, even if a position cue or panel order changes; use the **Sequence** column for story order.

| Panel ID | Sequence | Role |
| --- | --- | --- |
| P01-A | 1 | major |
| P01-B | 2 | major |
| P01-C | 3 | major |
| P01-D | 4 | overlapping insert (optional) |
| S01 | — | standalone image (S02, S03 … for further standalone images) |
| REF-01 | — | supplied reference image used as a T20/T21 source (REF-02 …) |

## Locked Spatial Layout & Set Geometry

Locks the fixed physical arrangement of the set so multi-bay, multi-cell, or multi-room scenes never merge, swap, or float. `Scene:` restates the relevant anchors concretely in every panel that shows them (never "same room").

| Zone (room / cell / bay) | Fixed position in world space or relative to the named reference viewpoint | Physical separation cues (wall, bars, doorway, gap, partition) | Floor / wall anchors (floor line, tiles, wall color/material, fixtures) | Applies from / through (Panel ID) |
| --- | --- | --- | --- | --- |
| | | | | |
| | | | | |

- **Reference viewpoint:** ___ (e.g., "standing at the entrance looking into the room") — or state that positions are in world space (e.g., "north wall", "east end").
- **Overall arrangement (in that reference frame):** ___
- **Reverse angles:** a camera looking the opposite way may legitimately flip screen left/right; describe screen placement in each panel's `Pose:` from that panel's camera, while the world-space order stays locked.
- **Fixed props attached to the set:** ___

## Reference-Image Continuation / Correction (T20 / T21)

Use when the user supplies an image to continue from (T20) or correct (T21). Record what stays and what changes; everything not listed under CHANGE is preserved.

- **Mode:** continuation (T20) | correction (T21)
- **Source image:** (name / link / REF ID)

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

## Active Character Persistent-State Blocks

Repeat this block for each active character and each persistent-state range. Never overwrite an earlier range, so earlier panels stay regenerable.

### [Character name] — Applies from: [Panel ID] · Applies through: [Panel ID or "open"]

#### Wardrobe Layer Progression State (visible geometry)
Describe the current visible shape of each layer, not the action that changed it: "jacket open, both front panels hanging beside the torso", "sleeves rolled to the elbows". Store the **complete persistent wardrobe state** for the range, including layers that are outside the crop of some panels (e.g., boots in a waist-up panel), so a later full-body panel keeps them. Visibility is filtered only when assembling each panel's prompt: whole items hidden by that panel's `Camera:` crop, camera angle, or occlusion may be dropped, partly visible items are included whole, and included items are never paraphrased or abbreviated. If the wardrobe is unchanged from the Default Scene Wardrobe in `visual-bible.md`, write "default (fallback)".

- **v2.1 directional tags:** tag details that sit on one side of a garment as (front), (back), or (both), e.g., "red bow (back)", so PF's visibility filter can drop whole items the panel's camera angle cannot see.
- **v2.1 anchored sizes:** size accessories and garment damage against body or garment landmarks, and state what stays intact, e.g., "collar-width red bow", "2-inch seam split at left shoulder, rest of sleeve intact" — never bare "large" / "huge" or escalating damage words.

| Layer | Present state (visible geometry) |
| --- | --- |
| Outer layer | (worn / open / removed / torn / displaced — describe how it sits) |
| Upper garment | |
| Lower garment (e.g., skirt / pants) | |
| Shoes / legwear | |
| Accessories | |
| Damage or displacement | |

#### Persistent Props, Marks & Injuries
| Item (persistent prop / mark / injury) | Present state (visible geometry) | Panels where visible (optional note; does not remove it from the snapshot) |
| --- | --- | --- |
| | | |

> Undergarment layers, skin marks (blush/tears written as visible skin geometry, pinkening), and anatomy visibility flags are tracked here, in this project's own copy, only when the opt-in module `modules/intimate-wardrobe-and-reactions.md` is enabled.

#### Support Notes (persistent only)
- **Default support context:** (e.g., standing on the workshop floor) — per-instant support, weight, hands, and contacts are recorded per Panel ID in `panel-specs/`.
- **Furniture/props rule:** never insert furniture or new support props without user authorization.

#### Approved Secondary Locks
| Lock | Approved by | PF compatibility | SB compatibility |
| --- | --- | --- | --- |
| | user | OK / conflict | OK / conflict |

## Per-Panel State Delta Log

Ledger of every persistent change and every correction, by Panel ID, with explicit scope.

| Panel ID | Character | Scope (panel-only / persistent) | Changed persistent layer / prop / mark (or corrected transient field) | New visible geometry | Adjacent-panel + `Atmosphere:` check | Lock version | Date / rationale |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P01-A | | persistent (page-start) | | | | | |
| P01-B | | | | | | | |

## Limb Count Reference
| Character | Arms | Hands | Legs | Notes |
| --- | --- | --- | --- | --- |
| | 2 | 2 | 2 | flag any extra or missing limb |
