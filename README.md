# grok-prompt-helper

Markdown folder flow for Grok Imagine multi-panel comic work. It keeps a persistent source of truth for visual bibles, continuity locks, panel specs, and freeze-frame prompts, so clothing, geometry, contacts, proportions, expressions, and speech bubbles don't drift between panels and iterations.

## Layout

```
README.md
reference/
└── visual-director-template-pack.md   # Visual Director Template Pack, T01–T25 (reference only)
project/
├── visual-bible.md                    # Visual Director: style, identity, proportions, base wardrobe, settings
├── continuity-locks.md                # Storyboard & Continuity: present state, contacts, support, version history
├── panel-specs/
│   └── TEMPLATE-page-01.md            # VD page map + SB per-panel frozen instant, QC and verdict
└── prompts/
    └── TEMPLATE-page-01-prompt.md     # Prompt-Format: assembly gate + copy-ready prompt fences
```

**New comic or story:** copy the whole `project/` folder to `projects/<project-name>/` (or a new branch), fill in `visual-bible.md`, and rename the templates to `page-01.md` / `page-01-prompt.md`. Keep the TEMPLATE files untouched as masters.

## Reference: Visual Director Template Pack (T01–T25)

`reference/visual-director-template-pack.md` holds the full pack. Cite templates and rules by ID (e.g., "T21", "Clothing State Rule"). Most-used entries:

| Need | Use |
| --- | --- |
| Plan a comic page (default: 3 major panels + 0–2 inserts) | **T19** Comic / Manga Page |
| Continue from a supplied image that is close to correct | **T20** Reference-Image Continuation (PRESERVE / CHANGE) |
| Fix errors in a mostly-right image | **T21** Reference-Image Correction / Edit (KEEP / CHANGE / FINAL STATE) |
| A small detail that answers a story question | **T18** Detail / Insert Shot |

## Specialist ownership

| Role | Owns |
| --- | --- |
| Grok Main | Coordinates the flow, routes changes to owners, runs final QC, outputs the ready prompt fence. |
| Visual Director (VD) | Visual intent, page map, camera, Frozen Instant Declaration (intent), State Continuity Block (clothing state, skin marks/pinkened-reddened, body proportions, anatomy visibility flags). Owner of `visual-bible.md`. |
| Storyboard & Continuity (SB) | Exact frozen instant, body geometry, support, contacts, Continuity Lock Inventory, clothing present-state, deltas, limb count. Owner of `continuity-locks.md`. |
| Prompt-Format (PF) | Literal freeze-frame template, Continuity Anchor, field boundaries, no sequential process language. Owner of `prompts/`. |

**Authority priority:** user correction > approved plan > owner output > suggestions.

## Routing

| Change | Route |
| --- | --- |
| New scene | VD → SB → PF → Main |
| Camera / layout | VD → affected SB → PF |
| Physical / contact / clothing | SB → PF, plus VD if framing is affected |
| Wording / template | PF only, unless it creates a physical contradiction |

## Prompt field order

```
Style:
Scene:        everything NOT attached to characters (visible environment, set pieces, background objects)
Character:    ┐
Clothes:      │
Hands:        │ repeat per visible person; supporting figure first when Spatial Anchor applies;
Expression:   │ omit unseen subfields but keep this order; omit Dialogue: if silent
Dialogue:     │
Pose:         ┘
Camera:       viewpoint, angle, height, shot distance, lens, perspective, crop ONLY — no scene details
Location:     optional broader setting / architectural anchor, only if distinct from Scene:
Atmosphere:   in-world light, weather, air, haze, color temperature
```

- **Standalone image:** `Style:` then `Scene:`.
- **Multi-panel page:** `Style:` first, then the layout header (exact positions with % width × % height), then `Scene:` at the **top of each panel**.

## Core rules

- **One Instant / Freeze-Frame:** every panel describes one photographable instant. No before/after, no motion sequence, no process language.
- **Spatial Anchor Rule:** when one figure supports or anchors another, describe the supporting figure completely first, regardless of reading order.
- **Elevated Support Rule:** a figure above the ground needs an explicit support (held, seated on, leaning on). Never insert furniture or props to create support unless the user authorizes it.
- **Secondary Lock Rule:** secondary details (marks, props, accessories, effects) are locked only after approval, and must not contradict the primary locks.
- **Dependency-Limited Corrections:** a user correction changes only the fields that depend on it. Everything else stays as approved.
- **One-Fence Copy Format:** each page's prompt is delivered as one self-contained code fence, ready to paste into Grok Imagine.
- **Position + % Cues:** multi-panel prompts locate panels by position and percentage size (e.g., `Top-right (55% W × 45% H)`), not by `PANEL 1:` / `INSERT:` title text, which Grok Imagine may render as bold text.
- **Repeat, Never Point Back:** never write "same as", "still", "again", or "as before". Repeat the full current state in every panel.
- **Non-Numeric QC:** no invented numerical quality scores. QC records concrete strengths, likely failure modes, and recommended fixes, plus a verdict.

## Page default

3 major panels + 0–2 small inserts (T19). Each panel is one timestamp. An insert must answer a storytelling question.
