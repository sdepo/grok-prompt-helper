# Visual Bible

**Owner:** Visual Director (VD)
**Framework Version:** v2.2-candidate · **Project Bible Version:** v0.1 (template)
**Reference:** `reference/visual-director-template-pack.md` (T01 Character Hero, T02 Outfit Showcase, Clothing State Rule, Constraint Rule) — planning reference only

## 1. Project Metadata

- **Title:**
- **Reference sheets:** (links or notes)
- **Opt-in module enabled:** no | yes — `modules/intimate-wardrobe-and-reactions.md`
- **Notes:**

> Generation mode (fresh / T20 continuation / T21 correction) is recorded per generation in the prompt file's Generation Log, not here.

## 2. Style & Rendering Lock (VD)

Paste this block verbatim as `Style:` in every prompt.

```
Style:
```

- **Medium:**
- **Linework:**
- **Rendering:**
- **Shading:**
- **Realism level:**
- **Palette:**
- **Lighting baseline:**

## 3. Character Identity Anchors (VD)

> This file is a **per-story working template**: populate it via **Step 0 — Canon Cast & Proportion Check** (`SKILL.md`) for the active story (in `projects/<name>/visual-bible.md` or the active chat bible). It is **not** a permanent multi-series character repository; keep this starter blank. Keep pairwise height comparisons in the **Relative Height Locks** table below, never inside a standalone `Character:` anchor.

Repeat this block for each character.

### [Character name]

#### Permanent Identity (never changes between scenes)
- **Adult status (MANDATORY, explicit):** e.g., "adult woman, late 20s" / "adult man, early 30s". Every character is declared an adult in plain words; this line is carried into every prompt that shows the character, including inserts.
- **SIGNATURE traits (must appear whenever that part of the character is inside the crop):**
- **Face / hair:**
- **Body proportions:** (e.g., petite / thin / athletic adult build; height). Phrase builds as adult builds.
- **Permanent skin marks / features:**
- **Default expression baseline:**

#### Character Anchor (verbatim — Permanent Identity only)
> Paste this block word for word into every prompt that shows this character, keeping only the traits visible in that panel's crop. It contains **no** `Clothes:` line. Clothing is never taken from this file's anchor.

```
Character: [NAME], [explicit adult status]
[permanent identity: face, hair, eyes, build/proportions, permanent marks, signature traits]
```

#### Default Scene Wardrobe (Fallback Only)
> Used for `Clothes:` **only** when `continuity-locks.md` has no present-state entry for this character at that Panel ID (i.e., the wardrobe is unchanged from the default). Whenever `continuity-locks.md` records a state, it wins.

- **Default outfit, layer by layer (visible geometry):**
- **Signature accessories / props worn:**

```
Clothes: [default outfit as visible geometry — fallback only]
```

### Relative Height Locks

Relational locks apply only when both characters are present in the same panel ("when A and B both present"). In the fence they go in `Pose:`.

| Character A | Character B | Relationship | Fence placement |
| --- | --- | --- | --- |
| | | (e.g., A is a head shorter than B) | `Pose:` of A or B |

## 4. Clothing source rule

`Clothes:` in every prompt is sourced **strictly from the project's `continuity-locks.md`** (the persistent wardrobe state for that character in the range covering that Panel ID, Standalone ID `S01`, or Reference ID `REF-01`). It falls back to the **Default Scene Wardrobe** above only when the wardrobe is unchanged. Panel specs reference the lock by Panel ID rather than acting as a second source.

## 5. Setting Landmarks & Lighting Baselines (VD)

> Setting pieces and background objects go in the prompt's `Scene:` field. The broader setting or architectural anchor goes in `Location:` only when distinct from `Scene:`. Light, weather, and air go in `Atmosphere:`.

| Location | Landmarks / set pieces | Lighting baseline |
| --- | --- | --- |
| | | |

## 6. Drift-Grouped Avoid Notes (VD)

Keep these short. State the desired result first (positive phrasing); add a constraint only for a predictable failure. These notes are planning aids; in the fence, fold the positive phrasing into the relevant field (`Character:`, `Pose:`) or keep it [Internal QC only].

- **Identity Bleed:** describe each character with its own positive signature traits. Avoid naming the other character's traits inside a character's prompt text, because those tokens can prime the bleed; test one-sided positive phrasing first.
  - [Character A]: [A's own signature traits]
  - [Character B]: [B's own signature traits]
- **Count Bleed:** state the wanted count positively, e.g., "exactly two arms and two hands per person", "only the characters listed for this panel".
- **Proportion Drift:** restate the locked build as an adult build, e.g., "petite, slim adult build", and the relative height lock when both characters are present.

## Version History

| Date | Version | Change | Rationale |
| --- | --- | --- | --- |
| | Project v0.1 | Initial template bible | Baseline |

Framework-level changes are recorded in the git history and on Issue #1, not in this project table, so project copies start clean.
