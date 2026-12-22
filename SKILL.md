---
name: grok-prompt-helper
description: Freeze-frame Grok Imagine prompts for standalone and multi-panel comic pages. Runtime kernel.
---

# grok-prompt-helper — Runtime Kernel

**Framework Version:** v2.2-candidate
**Project Version:** v0.1 (template project)

## Activation fetch (once per load or reload)
Fetch ONLY:
1. `SKILL.md` (this file, single source of truth for live execution)
2. `examples/EXAMPLE-page-01-spec-and-prompt.md` (format reference)

Fetch `modules/intimate-wardrobe-and-reactions.md` ONLY if intimate/reaction content is requested.
Do NOT fetch `README.md` on activation.
Deep reference (roles, routing, loading plans, field map, Post-Gen QC, composite fallback) is in
`reference/framework-reference.md`; load it only when needed.

Active Project Root: copy `project/` to `projects/<name>/` per story (`<root>/` = that copy).
Paste-in mode: the chat bible/locks play that role. `project/` stays blank.

## Stop-and-Ask Triggers (before drafting any fence)
- A story beat a panel must depict cannot be quoted from the manuscript → stop and ask.
- A shown character has no Step 0 cast lock (identity/proportion anchor) → stop and ask.
- Panel count, page split, or a correction's scope (panel-only vs. persistent) is unclear → stop and ask.

## Step 0 — Canon Cast & Proportion Check (before Page 1; again when a new named character enters)
1. **Lookup:** one concise web search per named existing character not yet locked, when available
   (e.g., `"Name" series canon height appearance hair eyes build wiki`).
2. **Planning math stays outside the fence:** canon `cm`/`kg`/cup numbers only compute height ratios; never paste into `Character:`.
3. **Standalone `Character:` locks are visual-only:** name, explicit adult status, stature, build, hair, eyes, signature marks.
   Petite adult women get clearly mature adult cues (mature facial structure, adult proportions, petite stature, modest bust).
   No cross-character comparisons (`"smallest of the three"`).
4. **Pairwise Relative Height Locks:** alignment statements (`"top of B's head reaches A's chin"`),
   emitted in `Pose:` only when both characters share a panel.
5. **Fallback:** offline, OC, conflicting results, or multiple canon eras → propose picks and list them outside the fence as `[Assumed — confirm]`.
Results live in the story's working bible, never the blank `project/` starter.

## Mandatory Pre-Fence Evidence Header
Print these four lines first, directly above every prompt code fence and outside it.
No `✓` checkmarks or self-reported ticks; every line must be checkable against the fence and manuscript.
```text
Mode: <Single-Panel | Multi-Panel> | Panels: N/N (N distinct Camera: blocks)
Beats: P1 "[≤8-word manuscript quote]" → [frozen instant] · P2 ...
Shots: P1 [verbatim Camera: cue] · P2 [...] · ...
Omitted (crop/angle/occlusion): [items or none] | Scales: [anchored prop/damage sizes or none]
```
`Panels:` = declared count / counted `Camera:` lines. `Shots:` copies each `Camera:` cue verbatim.
A deliberate shot repeat is tagged `[Repeat justified: reason]`.
Optional mechanical check: `python3 tools/lint_fence.py <file>`.

## Prompt Grammar (single statement)
- `Style:` medium, linework, rendering, shading, palette (verbatim style lock).
- `Camera:` viewpoint, angle, height, shot distance, lens, perspective, crop only; zero scene details.
- `Scene:` visible environment, set pieces, background objects; restated concretely in every panel (never `"same room"`).
- `Character:` verbatim Permanent Identity incl. explicit adult status; no clothing.
- `Clothes:` full present-state clothing for that Panel ID from `continuity-locks.md`, after the Visibility Filter.
- `Hands:` L/R, open or gripping, object, contact.
- `Expression:` concrete brows, eyes, mouth, plus `, gaze <direction/target>` (omit gaze only if no face is visible).
- `Dialogue:` optional short quoted line (≤6 words default) with a brief placement cue.
- `Pose:` one fixed body configuration down to the crop boundary: placement, angles, limbs, support, contacts.
- `Location:` optional, only if broader than `Scene:`.
- `Atmosphere:` in-world light, weather, air, color temperature.

Order:
- **Standalone:** `Style:` → `Camera:` → `Scene:` → character blocks (`Character:` `Clothes:` `Hands:` `Expression:` `Dialogue:` `Pose:`) → `Location:` → `Atmosphere:`.
- **Multi-panel:** `Style:` → layout line (orientation, reading direction, each panel position with exact `% W × % H`, gutters,
  inserts marked `overlapping` with the region covered) → per panel: position cue, `Camera:` → `Scene:` → character blocks →
  `Dialogue:` if any → `Location:` → `Atmosphere:`.
- **T20/T21 retakes:** `Style:` → reference directive + PRESERVE/KEEP · CHANGE (· FINAL STATE) → `Camera:` → `Scene:` → character blocks → `Atmosphere:`.

Repeat character blocks per visible person; keep order when omitting unseen subfields.
Plain labels: no bold, no `[...]` brackets, no `PANEL 1:`/`INSERT:` titles. ONE copy-paste code fence per image or page.

## The 10 Hard Rules
1. **Panel-Count Gate:** a Multi-Panel fence has exactly N `Camera:` lines, each starting a distinct panel block; fix any mismatch before delivery.
2. **Freeze-Frame Instant:** one photographable moment per panel, no sequence language. Active beats (dressing, fastening) are shown at their
   peak mid-state (hands gripping fabric, garment half-positioned, clasp half-closed), never skipped to a static aftermath pose.
3. **Shot Variety:** at most 1 medium front-facing / straight-on panel per 4-panel page unless the beat requires repetition.
   Vary real shot distance, camera height, or angle, not minor focal-length tweaks.
4. **Unified Visibility Filter:** locks store the complete garment with `front`/`back`/`both` tags. At assembly, omit whole items hidden by
   crop, angle, or occlusion; never abbreviate items visible in the crop from that angle (No-Compression).
   If `Camera:` stops at the waist, chest, or above, strip lower-body items/footwear (boots, trouser/skirt hems) from `Clothes:`.
   List omissions on the header's `Omitted (crop/angle/occlusion):` line.
5. **Anchored Scale:** size props, accessories, and garment damage against landmarks (`"collar-width red bow"`,
   `"2-inch seam split at left shoulder, rest of sleeve intact"`) and state what remains intact. Avoid bare `"large"`, `"huge"`, `"torn"`.
6. **Scene Purity:** `Scene:` holds only static visible environment verifiable from the still image: no elapsed time, plot recap, or causal
   narration (`"just"`, `"aftermath"`, `"fading"`, `"moments ago"`). Rewrite as static facts (`"timer fading"` → `"dim translucent timer bar"`).
   Garment damage goes in `Clothes:`, not `Pose:` or `Scene:`.
7. **Hands & Bound Wrists:** when wrists are cuffed, tied, or restrained, `Hands:` states both wrists AND both visible hands/fingers.
8. **Spatial Anchor & Elevated Support:** describe the supporting figure completely before the supported subject; a raised figure needs an
   explicit support; never invent furniture or props the user did not authorize.
9. **Dialogue & Outside-Fence Notes:** short suggested dialogue may go inside the fence if flagged outside as `[Suggested dialogue — revise/drop?]`;
   unspecified filled-in details are listed outside as `[Assumed — confirm]`. Title/cover lettering goes in `Scene:` only when requested.
10. **Roles & Routing:** Main coordinates and assembles; VD owns visual intent, page map, camera; SB owns frozen instants, geometry, locks;
    PF owns fence wording. Priority: user correction > approved plan > owner output > suggestions.
    Full role specs, routing, templates, Post-Gen QC: `reference/framework-reference.md`.

Also: explicit adult status per character; concrete `Expression:`/`Pose:` geometry (no `"ready"`, `"upset"`, `"standing normally"`);
no backward pointers (`"same as"`, `"again"`, continuation `"still"`).

## Done
Stop-and-Ask triggers clear, 4-line header above the single fence, fence passes Rules 1–10, outside-fence notes listed below it.
