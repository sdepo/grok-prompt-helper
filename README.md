# grok-prompt-helper

**Framework Version:** v2.0.1 · **Project Version:** v0.1 (template)

Markdown folder flow for Grok Imagine multi-panel comic work. It keeps a persistent source of truth for visual bibles, continuity locks, panel specs, and freeze-frame prompts, so clothing, geometry, contacts, proportions, expressions, and speech bubbles don't drift between panels and iterations.

> **Agents start at [`SKILL.md`](SKILL.md)** — entry point, loading plan per task type, single-agent sequential fallback, QC gates, and the spec-to-fence field map.

## Layout

```
SKILL.md                               # Host entry point: bootstrap, loading plan, roles, QC gates
README.md
reference/
└── visual-director-template-pack.md   # Visual Director Template Pack, T01–T25 (planning reference only; load on demand)
modules/
└── intimate-wardrobe-and-reactions.md # Opt-in: blush/tears, skin marks, anatomy visibility, undergarments, T12 checks
examples/
└── EXAMPLE-page-01-spec-and-prompt.md # Filled multi-panel example + dependency-limited correction walkthrough
project/
├── visual-bible.md                    # Visual Director: style, permanent identity, default scene wardrobe, settings
├── continuity-locks.md                # Storyboard & Continuity: present state by Panel ID, contacts, support, deltas
├── panel-specs/
│   └── TEMPLATE-page-01.md            # VD page map + SB per-panel frozen instant, Pre-Gen and Post-Gen QC
└── prompts/
    └── TEMPLATE-page-01-prompt.md     # Prompt-Format: Pre-Gen assembly gate + copy-ready prompt fences
```

**New comic or story:** `project/` is the clean starter. Copy the whole `project/` folder to `projects/<project-name>/` (or a new branch); that copy is the **Active Project Root**. Fill in `visual-bible.md` there, and rename the templates to `page-01.md` / `page-01-prompt.md`. Keep `project/` and the TEMPLATE files untouched as masters. `reference/`, `modules/`, and `examples/` stay at the repo root.

## Reference: Visual Director Template Pack (T01–T25)

`reference/visual-director-template-pack.md` holds the full pack as a **planning/directing reference**. Its legacy field labels are mapped to the authoritative output grammar in the *Planning-to-Output Mapping Banner* at the top of that file. **Do not load the whole pack every turn** — load only the T-sections a task needs. Cite templates and rules by ID (e.g., "T21", "Clothing State Rule"). Most-used entries:

| Need | Use |
| --- | --- |
| Plan a comic page (default: 3–4 panels) | **T19** Comic / Manga Page |
| Continue from a supplied image that is close to correct | **T20** Reference-Image Continuation (PRESERVE / CHANGE) |
| Fix errors in a mostly-right image | **T21** Reference-Image Correction / Edit (KEEP / CHANGE / FINAL STATE) |
| A small detail that answers a story question | **T18** Detail / Insert Shot |

## Specialist ownership

| Role | Owns |
| --- | --- |
| Grok Main | Coordinates the flow, routes changes to owners, runs final QC (Pre-Gen and Post-Gen), outputs the ready prompt fence. |
| Visual Director (VD) | Visual intent, page map, camera, focal priority, Frozen Instant Declaration (intent). Owner of `visual-bible.md`. |
| Storyboard & Continuity (SB) | Exact frozen instant, body geometry, support, contacts, Continuity Lock Inventory, clothing present-state, skin marks and anatomy visibility (when the opt-in module is enabled), deltas, limb count. Owner of `continuity-locks.md`. |
| Prompt-Format (PF) | Literal freeze-frame template, Continuity Anchor, field boundaries, no sequential process language. Owner of `prompts/`. |

**Authority priority:** user correction > approved plan > owner output > suggestions.

**Single-agent fallback:** one agent runs the roles sequentially, **VD → SB → PF → Main**, and labels the result as a single-agent sequential pass.

## Routing

| Change | Route |
| --- | --- |
| New scene | VD → SB → PF → Main |
| Camera / layout | VD → affected SB → PF |
| Physical / contact / clothing | SB → PF, plus VD if framing is affected |
| Wording / template | PF only, unless it creates a physical contradiction |

## Prompt field order (authoritative for final Grok Imagine output)

This order is the single authoritative serialization for every final prompt. The reference pack's Universal Prompt Order and T01–T25 labels are planning concepts only.

```
Style:
Scene:        everything NOT attached to characters (visible environment, set pieces, background objects)
Character:    ┐ verbatim Permanent Identity from visual-bible.md (incl. explicit adult status)
Clothes:      │ present state from continuity-locks.md (fallback: Default Scene Wardrobe)
Hands:        │ repeat per visible person; supporting figure first when Spatial Anchor applies;
Expression:   │ <facial expression>, gaze <direction/target>; omit unseen subfields but keep this order;
Dialogue:     │ omit Dialogue: if silent
Pose:         ┘
Camera:       viewpoint, angle, height, shot distance, lens, perspective, crop ONLY — no scene details
Location:     optional broader setting / architectural anchor, only if distinct from Scene:
Atmosphere:   in-world light, weather, air, haze, color temperature
```

- **Standalone image:** `Style:` then `Scene:`.
- **Multi-panel page:** `Style:` first, then the layout header (orientation, reading direction, exact positions with % width × % height, gutters, overlapping insets), then `Scene:` at the **top of each panel**.
- **Gaze / Eyeline** lives inside `Expression:`: `Expression: <facial expression>, gaze <direction/target>`.
- **T20/T21 fences:** `Style:` first, then the reference-image directive and PRESERVE/KEEP · CHANGE · FINAL STATE lines, then the same `Scene:` → character blocks → `Camera:` → `Location:` → `Atmosphere:` block (with optional `Dialogue:`).

## Core rules

- **One Instant / Freeze-Frame:** every panel describes one photographable instant. No before/after, no motion sequence, no process language. Final Test: *Could one camera exposure capture all conditions?*
- **Spatial Anchor Rule:** when one figure supports or anchors another, describe the supporting figure completely first, regardless of reading order.
- **Elevated Support Rule:** a figure above the ground needs an explicit support (held, seated on, leaning on). Never insert furniture or props to create support unless the user authorizes it.
- **Secondary Lock Rule:** secondary details (marks, props, accessories, effects) are locked only after approval, and must not contradict the primary locks.
- **Dependency-Limited Corrections:** a user correction changes only the corrected fact and the fields that depend on it. Everything else stays as approved. Each correction declares its scope (**panel-only** or **persistent**) and checks adjacent-panel continuity and `Atmosphere:` lighting.
- **One-Fence Copy Format:** each standalone image or comic page's prompt is delivered as one self-contained code fence, ready to paste into Grok Imagine.
- **Position + % Cues:** multi-panel prompts locate panels by position and percentage size (e.g., `Top-left (48% W × 46% H)`), not by `PANEL 1:` / `INSERT:` title text, which Grok Imagine may render as bold text.
- **Overlapping Insets:** every insert is marked `overlapping` with the region it covers, and the layout header states the reading direction and gutters, so Grok Imagine does not add an extra row.
- **Repeat, Never Point Back:** never write "same as", "as before", "again", or "still" as continuation ("still wearing", "still holding", "still <verb-ing>"). Freeze-frame phrases like "holds still" are fine. Repeat the full current state in every panel.
- **Identity vs. Wardrobe:** the verbatim Character Anchor holds Permanent Identity only; `Clothes:` is always sourced from `continuity-locks.md` for that Panel ID.
- **State Ownership:** persistent story state (wardrobe, persistent marks, persistent props/injuries) lives in `continuity-locks.md` in Applies from / through ranges; transient per-panel state (hands, contacts, gaze, expression) lives in `panel-specs/`.
- **Adult Status:** every character carries explicit adult-status framing (e.g., "adult woman, late 20s") in `visual-bible.md` and in every prompt that shows the character.
- **Non-Numeric QC:** no invented numerical quality scores. QC records concrete strengths, likely failure modes, and recommended fixes, plus a verdict — separately for the prompt (Pre-Gen) and the rendered image (Post-Gen).

## Page default

**3–4 panels per page by default.** **5 panels (3 major + 2 overlapping inserts) is an explicit exception**, noted with its reason in the Page Map. Each panel is one timestamp. An insert must answer a storytelling question.

## Starting defaults (to validate in live tests)

Lens choices (35mm / 50mm / 85mm; 24mm for wide establishing shots), the position + % layout syntax, and ≤6-word speech bubbles are **starting defaults**, not hard laws, until validated in live Grok Imagine tests.

## Generate-and-composite fallback

If a multi-panel % layout keeps drifting (extra row, merged or resized panels), or only one panel needs a retake, generate each panel as its own standalone fence from its Panel ID locks, retake only the failed panel, and composite the panels into the Page Map layout (positions, %, gutters, overlapping insets). Derive each panel's aspect ratio from page dimensions × its width/height % (see `SKILL.md` §8). Record every run in the Generation Log.
