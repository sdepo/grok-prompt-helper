# grok-prompt-helper

**Framework Version:** v2.2-candidate · **Project Version:** v0.1 (template)

Markdown folder flow for Grok Imagine multi-panel comic work. It keeps a persistent source of truth for visual bibles, continuity locks, panel specs, and freeze-frame prompts, so clothing, geometry, contacts, proportions, expressions, and speech bubbles don't drift between panels and iterations.

> **Agents start at [`SKILL.md`](SKILL.md)** — the slim runtime kernel (activation fetch, Stop-and-Ask triggers, Step 0, Pre-Fence Evidence Header, prompt grammar, 10 hard rules).
>
> **Activation fetch (v2.2-candidate):** on skill load or reload, fetch only `SKILL.md` and `examples/EXAMPLE-page-01-spec-and-prompt.md`, plus `modules/intimate-wardrobe-and-reactions.md` only if intimate/reaction content is requested. This `README.md` is for human onboarding and is **not** fetched on activation. Deep reference: [`reference/framework-reference.md`](reference/framework-reference.md) (not fetched on activation).

## Layout

```
SKILL.md                               # Runtime kernel (single source of truth; fetched on activation)
README.md                              # Human onboarding (not fetched on activation)
LIVE-TEST-LOG.md                       # Empirical log of live Grok Imagine test runs (findings batched before minor releases)
reference/
├── framework-reference.md             # Former full SKILL.md: roles, routing, field map, Post-Gen QC, rationale (not fetched on activation)
├── visual-director-template-pack.md   # Visual Director Template Pack, T01–T25 (planning reference only; load on demand)
tools/
├── lint_fence.py                      # Mechanical validator for prompt fences + evidence header (stdlib Python)
└── test_lint_fence.py                 # Unit tests for lint_fence.py
tests/
└── ab-bait-manuscript.md              # Frozen 5-page SFW manuscript for the v2.1 vs v2.2-candidate A/B test
modules/
└── intimate-wardrobe-and-reactions.md # Opt-in: blush/tears, skin marks, anatomy visibility, undergarments, T12 checks
examples/
└── EXAMPLE-page-01-spec-and-prompt.md # Filled multi-panel example + dependency-limited correction walkthrough
project/
├── visual-bible.md                    # Visual Director: style, permanent identity, default scene wardrobe, settings
├── continuity-locks.md                # Storyboard & Continuity: persistent state by range, locked spatial layout & set geometry, deltas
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
| Grok Main | Coordinates the flow, routes changes to owners, runs final QC (Pre-Gen and Post-Gen), outputs the ready prompt fence plus the Assumptions & Suggested Dialogue notes outside the fence. |
| Visual Director (VD) | Visual intent, page map, multi-page pacing, story-driven shot variety, camera, focal priority, title/cover page locks, Frozen Instant Declaration (intent). Owner of `visual-bible.md`. |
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

**v2.0.2:** `Camera:` comes **before** `Scene:`. In live Grok Imagine tests, putting the camera first stopped legs and crops from being cut off.

```
Style:
Camera:       viewpoint, angle, height, shot distance, lens, perspective, crop ONLY — zero scene details
Scene:        everything NOT attached to characters (visible environment, set pieces, background objects), restated concretely in every panel
Character:    ┐ verbatim Permanent Identity from visual-bible.md (incl. explicit adult status), copied in full every time
Clothes:      │ full present state from continuity-locks.md (fallback: Default Scene Wardrobe), copied in full every time
Hands:        │ repeat per visible person; supporting figure first when Spatial Anchor applies;
Expression:   │ concrete brows/eyes/mouth, gaze <direction/target>; omit unseen subfields but keep this order;
Dialogue:     │ omit Dialogue: if silent
Pose:         ┘ explicit body geometry down to the Camera: crop boundary
Location:     optional broader setting / architectural anchor, only if distinct from Scene:
Atmosphere:   in-world light, weather, air, haze, color temperature
```

- **Standalone image:** `Style:` → `Camera:` → `Scene:` → character blocks → `Location:` → `Atmosphere:`.
- **Multi-panel page:** `Style:` first, then the layout header (orientation, reading direction, exact positions with % width × % height, gutters, overlapping insets). **Each panel opens with `Camera:` as its first line, followed immediately by `Scene:`**, then character blocks, `Location:`, `Atmosphere:`.
- **Gaze / Eyeline** lives inside `Expression:`: `Expression: <facial expression>, gaze <direction/target>`.
- **T20/T21 fences:** `Style:` first, then the reference-image directive and PRESERVE/KEEP · CHANGE · FINAL STATE lines, then the same `Camera:` → `Scene:` → character blocks → `Location:` → `Atmosphere:` block (with optional `Dialogue:`).

## Core rules

- **One Instant / Freeze-Frame:** every panel describes one photographable instant. No before/after, no motion sequence, no process language. Final Test: *Could one camera exposure capture all conditions?*
- **Spatial Anchor Rule:** when one figure supports or anchors another, describe the supporting figure completely first, regardless of reading order.
- **Elevated Support Rule:** a figure above the ground needs an explicit support (held, seated on, leaning on). Never insert furniture or props to create support unless the user authorizes it.
- **Secondary Lock Rule:** secondary details (marks, props, accessories, effects) are locked only after approval, and must not contradict the primary locks.
- **Dependency-Limited Corrections:** a user correction changes only the corrected fact and the fields that depend on it. Everything else stays as approved. Each correction declares its scope (**panel-only** or **persistent**) and checks adjacent-panel continuity and `Atmosphere:` lighting.
- **One-Fence Copy Format:** each standalone image or comic page's prompt is delivered as one self-contained code fence, ready to paste into Grok Imagine.
- **Position + % Cues:** multi-panel prompts locate panels by position and percentage size (e.g., `Top-left (48% W × 46% H)`), not by `PANEL 1:` / `INSERT:` title text, which Grok Imagine may render as bold text.
- **Overlapping Insets:** every insert is marked `overlapping` with the region it covers, and the layout header states the reading direction and gutters, so Grok Imagine does not add an extra row.
- **Repeat, Never Point Back:** never write "same as", "as before", "again", "same room", "same <place/outfit/prop>", or "still" as continuation ("still wearing", "still holding", "still <verb-ing>"). Freeze-frame phrases like "holds still" are fine. Repeat the full current state, including concrete visible environment details in every panel's `Scene:`, in every panel.
- **Concrete Geometry:** `Expression:` and `Pose:` never use vague mood/concept shorthand (e.g., "Expression: ready", "Expression: upset", "Pose: standing in final display pose"). `Expression:` names brows, eyes, mouth, and gaze; `Pose:` describes visible body geometry down to the `Camera:` crop boundary (torso facing, shoulders, hips, weight, leg/thigh stance when framed head-to-mid-thigh or full-body).
- **Cuffed / Bound Wrists:** when wrists are cuffed, tied, or restrained, `Hands:` describes both wrists AND both visible hands/fingers (position, palm direction, finger curl/grip).
- **No Compression:** never paraphrase or abbreviate any *included* item of the verbatim `Character:` or the full present-state `Clothes:` on later panels or later pages; copy included items in full every time. The only permitted omission is dropping **whole items** hidden by that panel's `Camera:` crop, its camera angle, or occlusion (Unified Visibility Filter; partly visible items are included whole). **Named exception:** T20/T21 `Character:` may be shortened when the supplied reference image already locks identity, always keeping explicit adult status.
- **Locked Spatial Layout & Set Geometry:** fixed room/cell/bay order defined in world space or relative to a named reference viewpoint (a reverse camera angle may flip screen left/right), separation cues, and floor/wall anchors are locked in `continuity-locks.md` and restated in `Scene:`, so multi-bay or multi-cell scenes never merge or float.
- **Identity vs. Wardrobe:** the verbatim Character Anchor holds Permanent Identity only; `Clothes:` is always sourced from `continuity-locks.md` for that Panel ID.
- **State Ownership:** persistent story state (wardrobe, persistent marks, persistent props/injuries) lives in `continuity-locks.md` in Applies from / through ranges; transient per-panel state (hands, contacts, gaze, expression) lives in `panel-specs/`.
- **Adult Status:** every character carries explicit adult-status framing (e.g., "adult woman, late 20s") in `visual-bible.md` and in every prompt that shows the character.
- **Non-Numeric QC:** no invented numerical quality scores. QC records concrete strengths, likely failure modes, and recommended fixes, plus a verdict — separately for the prompt (Pre-Gen) and the rendered image (Post-Gen).

## Workflow: Step 0 Canon Cast & Proportion Check

Before drafting Page 1 or any standalone image, **Step 0** (`SKILL.md`) checks every named character whose identity anchor or Relative Height Lock is not yet locked in the active story's working bible. When web search is available it looks up canon visual details (one query per named existing character), keeps canon numbers only as planning notes outside the fence, and writes standalone `Character:` anchors with visual-only cues (petite adults described with clearly mature adult cues; no cross-character comparisons). Canon height differences become pairwise Relative Height Locks, emitted only when both characters share a panel. Without search, for OCs, or with multiple canon eras, proposed picks are flagged `[Assumed — confirm]`. Results stay in the active story's working bible, never in the blank `project/` starter.

## v2.1 → v2.2-candidate summary

v2.1 targeted multi-panel drift seen in live tests ([`LIVE-TEST-LOG.md`](LIVE-TEST-LOG.md)) but grew `SKILL.md` and left contradictions (e.g., crop-only wording) and a stale example. v2.2-candidate keeps those rules in the slim runtime [`SKILL.md`](SKILL.md), fixes the example, and adds `tools/lint_fence.py`. Status: hypothesis (pending A/B).

- **4-line Pre-Fence Evidence Header:** printed first, above and outside every prompt fence — mode and panel count, quoted story beats, verbatim shot cues, and omitted items/anchored scales. No checkmarks; if beats can't be quoted or Step 0 cast locks are missing, the agent stops and asks. A Multi-Panel fence must hold exactly N `Camera:` blocks.
- **Visibility Filter:** complete garment state (with front/back/both tags) stays in `continuity-locks.md`; prompts omit whole items hidden by crop, camera angle, or occlusion and never shorten visible items.
- **Anchored Scale & Damage:** props, accessories, and garment damage are sized against body/garment landmarks, with what stays intact stated, instead of "large"/"huge".
- **Active-Beat Fidelity:** action and dressing beats are shown at their peak mid-state instant, not as a static pose afterward; medium front-facing shots are capped at 1 per 4-panel page unless the beat needs repetition; `Scene:` holds only static visible environment.

## Page default

**Multi-page pacing gate (VD):** evaluate story-beat density up front and split dense multi-beat stories across multiple pages instead of crowding the whole story into one page.

**Story-driven shot variety (VD):** vary shot distance, camera height, angle, or framing across consecutive panels based on what just happened and what is happening now; repeating the same default medium shot across adjacent panels is allowed only for a deliberate storytelling reason (e.g., comedy, freeze beat, deliberate repetition). This applies within a page and across Page N's last panel → Page N+1's first panel.

**Title / cover pages (VD) — situational, only when requested by the user:** lock the title lettering text, placement/typography, and visual setup beat up front. Title lettering serializes inside `Scene:` with the exact quoted title string, placement, and typography. Single-image covers are allowed outside the 3–4 panel story-page default.

**3–4 panels per page by default.** **5 panels (3 major + 2 overlapping inserts) is an explicit exception**, noted with its reason in the Page Map. Each panel is one timestamp. An insert must answer a storytelling question.

## Starting defaults (to validate in live tests)

Lens choices (35mm / 50mm / 85mm; 24mm for wide establishing shots), the position + % layout syntax, and ≤6-word speech bubbles are **starting defaults**, not hard laws, until validated in live Grok Imagine tests.

## Generate-and-composite fallback

If a multi-panel % layout keeps drifting (extra row, merged or resized panels), or only one panel needs a retake, generate each panel as its own standalone fence from its Panel ID locks, retake only the failed panel, and composite the panels into the Page Map layout (positions, %, gutters, overlapping insets). Derive each panel's aspect ratio from page dimensions × its width/height % (see `reference/framework-reference.md` §8). Record every run in the Generation Log.

## Assumptions & Suggested Dialogue checkpoint

Whenever VD, SB, or PF fills in unspecified details (prop/sash colors, whether an item stays on across scenes, pose defaults), Main lists them as short `[Assumed — confirm]` bullets **outside** the prompt fence for the user to approve or override. Suggested short (≤6-word) dialogue lines inside the fence are allowed and encouraged when they strengthen a beat, as long as Main flags each added line outside the fence with `[Suggested dialogue — revise/drop?]`.
