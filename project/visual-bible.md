# Visual Bible

**Owner:** Visual Director (VD)
**Bible version:** v1.1.0
**Reference:** `reference/visual-director-template-pack.md` (T01 Character Hero, T02 Outfit Showcase, Clothing State Rule, Constraint Rule)

## 1. Project Metadata

- **Title:**
- **Generation mode:** fresh generation | continuation (T20) | correction (T21)
- **Reference sheets:** (links or notes)
- **Notes:**

## 2. Style & Rendering Lock (VD)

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

Repeat this block for each character.

### [Character name]

#### Permanent Identity (never changes between scenes)
- **SIGNATURE traits (CAPS = must appear every panel):**
- **Adult status:** adult | 18+ (state explicitly when relevant)
- **Face / hair:**
- **Body proportions:** (e.g., petite / thin / A-cup / flat / athletic; height)
- **Permanent skin marks / features:**
- **Default expression baseline:**

#### Scene Wardrobe (changes by scene; present state lives in `continuity-locks.md`)
- **Default outfit, layer by layer:**
- **Signature accessories / props worn:**

#### Character Anchor (verbatim, concise)
> Paste this block word for word into every prompt that shows this character. Permanent identity first, then the scene outfit. Never write "same as" or "as before".

```
Character: [NAME]
[permanent identity: adult status, face, hair, build/proportions, signature traits]
Clothes: [scene outfit as visible geometry]
```

### Relative Height Locks

| Character A | Character B | Relationship |
| --- | --- | --- |
| | | (e.g., A is a head shorter than B) |

## 4. Base Wardrobe & Major Props Inventory (VD)

> The per-panel **present state** in `continuity-locks.md` and `panel-specs/` ALWAYS overrides these default outfits.

| Character | Default outfit (layer by layer) | Major props |
| --- | --- | --- |
| | outer / lower / undergarments / shoes / accessories | |

## 5. Setting Landmarks & Lighting Baselines (VD)

> Setting pieces and background objects go in the prompt's `Scene:` field. The broader setting or architectural anchor goes in `Location:` only when distinct from `Scene:`. Light, weather, and air go in `Atmosphere:`.

| Location | Landmarks / set pieces | Lighting baseline |
| --- | --- | --- |
| | | |

## 6. Drift-Grouped Avoid Notes (VD)

Keep these short. State the desired result first (positive phrasing); add a constraint only for a predictable failure.

- **Identity Bleed (two-way):** each character's note names the other characters' signature traits. Add both directions or neither.
  - [Character A]: [A's own signature traits] — distinct from [B], who has [B's traits]
  - [Character B]: [B's own signature traits] — distinct from [A], who has [A's traits]
- **Contract Bleed:** state the wanted count positively, e.g., "exactly two arms and two hands per person", "only the characters listed for this panel".
- **Proportion Drift:** restate the locked build, e.g., "petite, slim adult build" and the relative height lock.

## Version History

| Date | Version | Change | Rationale |
| --- | --- | --- | --- |
| | v1.0.0 | Initial bible | Baseline |
| | v1.1.0 | Split permanent identity vs. scene wardrobe; added verbatim Character Anchor; positive-first avoid notes | Approved Manga Pack upgrades |
