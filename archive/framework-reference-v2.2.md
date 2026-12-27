---
name: grok-prompt-helper
description: Build and maintain freeze-frame Grok Imagine prompts for standalone images and multi-panel comic pages using the Markdown folder flow (visual bible, continuity locks, panel specs, prompt fences). Use when creating a new scene, a multi-panel page, a panel retake or edit, or a continuity fix.
---

# grok-prompt-helper — Framework Reference (deep reference, not fetched on activation)

> **v2.2-candidate:** This file is the former full `SKILL.md`, kept as the human/deep reference for roles, routing, loading plans,
> the spec-to-fence field map, layout rules, composite fallback, wording lint, Post-Gen QC, file-update rules, and rationale.
> It is **not** fetched on activation. The runtime single source of truth is the slim root [`SKILL.md`](../SKILL.md);
> if anything here conflicts with it, `SKILL.md` wins.

**Framework Version:** v2.2-candidate
**Project Version:** v0.1 (template project; each project bumps its own version independently of the framework)
**Authoritative output grammar:** root `SKILL.md` → *Prompt Grammar* (also `project/prompts/TEMPLATE-page-01-prompt.md`).

This file tells an agent (Grok Main or any single host agent) how to adopt the folder flow, which files to load, and how to run the four specialist roles.

## 1. Bootstrap — reading order

1. This `SKILL.md` (entry point, loading plan, rules).
2. `README.md` (layout, ownership, routing, authoritative field order, core rules).
3. The task-specific files from the loading plan below.
4. Only the needed T-sections of `reference/visual-director-template-pack.md`, on demand.

> **Do NOT load the whole `reference/visual-director-template-pack.md` every turn.** It is a planning/directing reference. Load only the T-sections relevant to the task (see table below). If a pack template conflicts with the authoritative field order, the authoritative field order wins.

### Active Project Root
- `project/` is the **clean starter**. Never fill it in directly.
- For a new comic or story, copy `project/` to `projects/<name>/`. That copy is the **Active Project Root**.
- In the loading plan, `<root>/` means the Active Project Root (`projects/<name>/`, or `project/` only while reviewing the blank starter).
- `SKILL.md`, `README.md`, `reference/`, `modules/`, and `examples/` stay at the repo root and are shared by all projects.

### Supported host modes
- **Filesystem / GitHub agent:** reads and writes the Markdown files directly in the repo or working folder. "Persistent" means committed/saved files.
- **Paste-in / Grok.com chat:** the user pastes the relevant files (per the loading plan) into the chat. The agent returns the updated file contents as labeled Markdown blocks for the user to save back. "Persistent" means the latest saved copies the user keeps. Role outputs are labeled by owning file instead of written to disk.

## 2. Loading plan by task type

| Task type | Load | Reference pack (on demand only) | Optional module |
| --- | --- | --- | --- |
| **New Scene** (standalone image) | `<root>/visual-bible.md`, `<root>/continuity-locks.md`, `<root>/prompts/TEMPLATE-page-01-prompt.md` (standalone fence) | T01 or the closest scene template (T03, T07, T09 …) | if intimate/reaction content is requested |
| **Multi-Panel Page** | `<root>/visual-bible.md`, `<root>/continuity-locks.md`, `<root>/panel-specs/TEMPLATE-page-01.md`, `<root>/prompts/TEMPLATE-page-01-prompt.md`, `examples/EXAMPLE-page-01-spec-and-prompt.md` (format reference) | T19 (+ T18 for inserts) | if relevant |
| **Panel Retake / Edit** (supplied image mostly right) | `<root>/visual-bible.md` (verbatim identity + Style lock), `<root>/continuity-locks.md` (T20/T21 PRESERVE / CHANGE block + State Delta Log), the page's prompt file, the affected panel's spec section | T21 (correction) or T20 (continuation) | if relevant |
| **Continuity Fix** (state/contact/clothing drift) | `<root>/continuity-locks.md`, affected `<root>/panel-specs/` section, `<root>/visual-bible.md` §3 (identity only) | Clothing State Rule, Hands Rule, Physical Contact Rule | if relevant |
| **Single-Panel Fallback** (page layout drifts or one panel must be retaken) | `<root>/visual-bible.md`, `<root>/continuity-locks.md`, the page's spec + prompt; extract only the target panel's block | T18 (insert) or closest single-image template | if relevant |

**Opt-in module:** `modules/intimate-wardrobe-and-reactions.md` holds blush/tears scales, skin marks/pinkening, anatomy visibility flags, undergarment progression, and T12-specific checks. Load it only when the user requests that content. Explicit adult-status framing is mandatory in core files regardless of the module.

## 3. Specialist roles

| Role | Owns |
| --- | --- |
| **Grok Main** | Coordinates the flow, routes changes, tracks approvals and locks, assembles and delivers the copy-ready fence. Runs final QC (Pre-Gen before generation, Post-Gen after). Never silently rewrites specialist decisions. |
| **Visual Director (VD)** | Visual intent, page map, shot hierarchy, camera plan, focal priority, pacing, mood, approved effects, Frozen Instant Declaration (intent). Owner of `visual-bible.md`. |
| **Storyboard & Continuity (SB)** | Exact frozen instant, body geometry, support, contacts, hand assignments, limb count, clothing present-state, deltas, eyeline, bubble ownership. Owner of `continuity-locks.md`. |
| **Prompt-Format (PF)** | Freeze-frame wording, Continuity Anchor, field boundaries, spatial-anchor ordering in prompt text, secondary lock proposals, T20/T21 blocks, duplication audit, copy-ready fences. Owner of `prompts/`. Flags conflicts rather than compromising. |

**Authority priority:** user correction > approved plan > owner output > suggestions.

### Routing
| Change | Route |
| --- | --- |
| New scene | VD → SB → PF → Main |
| Camera / layout | VD → affected SB → PF |
| Physical / contact / clothing | SB → PF, plus VD if framing is affected |
| Wording / template | PF only, unless it creates a physical contradiction |

### Multi-agent vs. single-agent execution
- **Multi-agent:** separate VD, SB, and PF agents hand off in routing order; Main assembles.
- **Single-agent sequential fallback:** when one agent runs everything, it performs the roles **in sequence — VD → SB → PF → Main** — recording each role's output under its owning file before moving on (written to disk in filesystem mode, returned as labeled blocks in paste-in mode), and marks the output "single-agent sequential pass" so later reviewers know no independent specialist review occurred. Do not skip SB's geometry/contact checks or PF's gate.

## 4. Authoritative prompt grammar (v2.0.2)

> **v2.0.2 order (improved crop compliance in initial live tests):** `Camera:` comes **before** `Scene:`. In Derek's blind Grok.com Expert tests, putting the camera first stopped Grok Imagine from cutting off legs or crops.

```
Style:        medium, linework, rendering, shading, realism, palette
Camera:       viewpoint, angle, height, shot distance, lens, perspective, crop ONLY — zero scene details
Scene:        everything NOT attached to characters (visible environment, set pieces, background objects), restated concretely in every panel
Character:    ┐ name + explicit adult status + visible permanent identity (from visual-bible.md, verbatim)
Clothes:      │ present-state clothing from continuity-locks.md (fallback: Default Scene Wardrobe)
Hands:        │ L/R, visible, open/gripping, object, contact
Expression:   │ <facial expression>, gaze <direction/target>   ← Gaze / Eyeline lives here
Dialogue:     │ short quoted line (default ≤6 words); optional tail/no-go cue; omit if silent
Pose:         ┘ frozen body configuration, orientation, limbs, support, non-hand contacts, left/center/right placement, relative height
Location:     optional broader setting / architectural anchor, only if distinct from Scene:
Atmosphere:   in-world light, weather, air, haze, color temperature
```

- **Standalone image:** `Style:` → `Camera:` → `Scene:` → character blocks → `Location:` → `Atmosphere:`.
- **Multi-panel page:** `Style:` first, then the layout header (orientation, reading direction, exact positions with % width × % height, gutters, overlapping insets). **Each panel opens with `Camera:` as its first line, followed immediately by `Scene:`**, then character blocks, `Location:`, `Atmosphere:`. Single-panel fallback fences follow the standalone order.
- Character blocks repeat per visible person; the supporting figure is described completely first when the Spatial Anchor Rule applies, independent of reading order. Omit unseen subfields without reordering.
- **Gaze / Eyeline** is folded into `Expression:` as `, gaze <direction/target>`. It is never dropped when a face/eyeline is visible and never becomes its own field. When no face or eyeline is visible (object-only inserts, rear-view panels), omit the gaze clause; Pre-Gen QC records it as `N/A`.
- **Verbatim anchor = Permanent Identity only.** Never copy `Clothes:` from `visual-bible.md`; `Clothes:` comes from `continuity-locks.md` for that Panel ID (fallback: Default Scene Wardrobe when unchanged). Include only identity traits and layers that are inside the panel's crop, keeping the anchor's wording for what is visible.
- **No compression vs. crop-limited:** **No compression** means never paraphrasing or abbreviating any *included* item of `Character:` or `Clothes:`. The only permitted omission is dropping **whole items** hidden by that panel's `Camera:` crop, its camera angle, or occlusion (v2.1 Unified Visibility Filter, §4A); a partly visible item is included whole. **Named exception:** T20/T21 `Character:` may be shortened when the supplied reference image already locks identity, always keeping explicit adult status. The complete wardrobe state stays stored in `continuity-locks.md`; visibility is filtered only when assembling each panel's prompt.
- **T20/T21 fences:** `Style:` is always first; the `Use the supplied image…`, PRESERVE/KEEP, CHANGE, and FINAL STATE lines follow `Style:`; then `Camera:` → `Scene:` → character blocks (with optional `Dialogue:`) → optional `Location:` → `Atmosphere:`. `Character:` is the verbatim Permanent Identity, or shortened when the supplied reference image already locks identity, always keeping explicit adult status; the fence otherwise stays self-contained.
- **Concrete geometry (v2.0.2):** `Expression:` uses concrete visible facial geometry — brows, eyes, mouth — plus gaze direction/target. `Pose:` uses explicit visible body geometry all the way down to the `Camera:` crop boundary: torso facing, shoulders, hips, weight distribution, and leg/thigh stance when framed head-to-mid-thigh or full-body. Vague mood/concept shorthand is banned (e.g., `"Expression: ready"`, `"Expression: upset"`, `"Pose: standing in final display pose"`).
- **Cuffed / bound wrists:** whenever wrists are cuffed, tied, or restrained, `Hands:` describes **both wrists AND both visible hands/fingers** (position, palm direction, finger curl/grip), so Grok Imagine never drops or hides the hands.
- **No compression:** PF never paraphrases, abbreviates, or drops the verbatim `Character:` (Permanent Identity) or the full present-state `Clothes:` (item, color/material, fit, exact visible geometry) on later panels or later pages. Copy them in full every single time.
- **Plain text inside fences:** pack templates use bold Markdown (`**Style:**`); emit plain `Style:` with no asterisks.

## 4A. v2.1 Delivery Rules (Pre-Fence Evidence Header & fidelity filters)

### Mandatory 4-line Pre-Fence Evidence Header
Print these four lines **first**, directly **above** every prompt code fence and **outside** it, so they never enter Grok Imagine. Use no `✓` checkmarks and no self-reported pass ticks — every line is evidence the user can check against the fence and the manuscript.

```text
Mode: <Single-Panel | Multi-Panel> | Panels: N/N (N distinct Camera: blocks)
Beats: P1 "[≤8-word manuscript quote]" → [frozen instant] · P2 ...
Shots: P1 [verbatim Camera: cue] · P2 [...] · ...
Omitted (crop/angle/occlusion): [items or none] | Scales: [anchored prop/damage sizes or none]
```

- **`Mode:`** comes from the §2 task paths: `New Scene` and `Single-Panel Fallback` → `Single-Panel`; `Multi-Panel Page` → `Multi-Panel`; `Panel Retake / Edit` → whichever it targets. No separate path-split section.
- **`Panels:`** = declared panel count / counted `Camera:` lines in the fence.
- **`Beats:`** quotes the manuscript sentence(s) each panel depicts (≤8 words) and names the frozen instant chosen.
- **`Shots:`** copies each panel's `Camera:` cue verbatim from the fence.
- **Stop and ask** before drafting the fence if a story beat cannot be quoted from the manuscript, or if Step 0 cast locks are missing.
- **Structural panel-count gate:** when `Mode: Multi-Panel`, the fence contains **exactly N** separate `Camera:` lines, each opening a distinct `Camera → Scene → character` panel block. Repair any count mismatch before delivering.

### Shot variety (anti-autopilot)
- Medium front-facing shots: **at most 1 per 4-panel page**, unless the story beat explicitly requires repetition (dialogue, tension, matched action); note that reason in the panel spec.
- Count variety only by real changes in shot distance or camera height/angle, not tiny focal-length tweaks (e.g., 35mm vs. 50mm). The §6 story-driven shot-variety rule still applies.

### Active-beat freeze-frame fidelity
- Never skip an active action or dressing beat into a static "standing in costume afterward" pose.
- Pick the peak photographable **mid-state** instant and express it as concrete geometry (hands gripping fabric, garment half-positioned, strap taut).
- At least one panel depicts the turn beat itself.

### Unified Visibility Filter (No Compression + crop/angle/occlusion)
- `continuity-locks.md` stores the **complete** garment state, tagging directional details (`front` / `back` / `both`) where helpful.
- At prompt assembly, **omit whole items hidden by crop, camera angle, or occlusion** (e.g., a back bow in a front-facing shot). **Never abbreviate or paraphrase visible items.**
- Three-quarter views include partly visible items whole.
- List every omitted item on the header's `Omitted` line.

### Anchored scale for props, accessories & garment damage
- Replace unanchored intensifiers (`"large"`, `"huge"`, `"massive"`) and escalating damage adjectives with concrete body or garment landmarks.
- Accessories: e.g., `"collar-width red bow"`. Garment damage: e.g., `"2-inch seam split at left shoulder, rest of sleeve intact"` — state what remains intact so the generator does not escalate damage.
- Record the anchors on the header's `Scales:` line.

### Scene purity (visual-verifiability test)
- `Scene:` holds only static visible environment verifiable from the still image — no elapsed time, plot recap, or causal narration. Lint hints: `"just"`, `"aftermath"`, `"forced"`, `"fading"`, `"recently"`.
- Rewrite dynamic or narrative hints into static visible facts, e.g., `"timer fading"` → `"dim translucent timer bar"`.
- Garment damage stays in `Clothes:`, not `Pose:` or `Scene:`.

## 5. Core rules (preserved from v1)


- **One Instant / Freeze-Frame:** every panel is one photographable instant. Final Test: *Could one camera exposure capture all conditions?* No sequential process language.
- **Spatial Anchor Rule:** supporting figure described completely before the main subject, independent of reading order.
- **Elevated Support Rule:** a figure above the ground needs an explicit support; never insert furniture or props unless the user authorizes it.
- **Secondary Lock Rule:** PF proposes secondary locks after core geometry is approved; SB checks compatibility (one round-trip unless geometry changes).
- **Dependency-Limited Corrections:** change only the corrected fact and its necessary physical/visual dependencies; preserve everything else. Every correction declares its scope — **panel-only** or **persistent** — and runs the adjacent-panel continuity check and the `Atmosphere:` lighting dependency check (`continuity-locks.md` → *State Ownership & Precedence*).
- **One-Fence Copy Format:** one fence per standalone image or per comic page; no backward pointers.
- **Repeat, Never Point Back:** repeat the full current state in every panel. `"same room"` and `"same <place/outfit/prop>"` are banned shortcuts; every panel's `Scene:` restates its concrete visible environment details.
- **Position + % Cues:** panels are located by position and % size, never `PANEL 1:` / `INSERT:` titles.
- **Non-Numeric QC:** no invented numerical scores.

## Step 0. Canon Cast & Proportion Check (before Page 1 or any standalone image)

**v2.0.4.** Run this once per story **before drafting Page 1** (or any standalone image), and again whenever a new named character enters the story.

- **Trigger:** the story names characters whose Permanent Identity anchors or Relative Height Locks are not yet locked in the active story's working bible (`<root>/visual-bible.md`, or the active chat bible in paste-in mode). Owner: VD drafts the anchors and height locks; Main surfaces the checkpoint; Pre-Gen QC gates it (§12).
- **Where results live:** in the active story's working bible (`projects/<name>/visual-bible.md`) or the active chat bible — **never** in the repo's blank `project/visual-bible.md` starter, and never as a multi-series character roster in this repo.

### 0.1 Canon search (when web search is available)
1. List every named character in the story.
2. For each named **existing** character not yet locked, run **one concise lookup** (e.g., `"<Character name>" <series> canon height appearance hair eyes build wiki`). Collect: canon height, build/silhouette, hair color/length, eye color, distinctive marks/tattoos, and the canon era/version that fits the story.
3. For original characters (OCs), skip the search and go to 0.4.

### 0.2 Translate into visual-only standalone `Character:` locks
- Keep canon numbers (`cm`, `kg`, cup codes) **only as internal planning notes outside the prompt fence**, used to calculate height ratios. Never paste them into `Character:`.
- Write each standalone anchor with clear, directly renderable visual cues: stature, shoulder/waist/hip silhouette, hair, eyes, signature marks, plus explicit adult status.
- **Petite adult women:** describe clearly mature adult visual cues (mature facial structure, adult proportions, petite stature, compact build, small/modest bust) instead of weight numbers or vague shorthand that could skew youthful. Petite is a normal adult body type; the goal is that the render reads unmistakably as a petite **adult** woman.
- **No cross-character comparisons inside standalone anchors.** Never write phrases like `"smallest chest of the three"` or `"largest bust of the three"` inside a `Character:` block — they break solo panels and violate Identity Bleed. Each anchor describes only that character's own traits.

### 0.3 Pairwise Relative Height Locks
- Convert canon height differences into concrete visual alignment statements, e.g., `"top of Character B's head reaches Character A's chin"` or `"… reaches Character A's collarbone"`, and record them in the working bible's **Relative Height Locks** table.
- Emit a pair's Relative Height Lock (in `Pose:`) **only when both characters appear in the same panel**.

### 0.4 Fallback & `[Assumed — confirm]` checkpoint
- If web search is unavailable (offline, or paste-in mode), or a character is an OC, draft proposed build/height proportions and list them outside the fence under **`[Assumed — confirm]`** before generating. In paste-in mode, ask the user to paste or confirm the character details.
- If a character has multiple canon eras/hairstyles (e.g., pre- vs. post-timeskip), pick the era that fits the story, write the anchor for that version, and flag the era/hairstyle pick under **`[Assumed — confirm]`**.
- If search results conflict or are missing for a trait, propose it and flag it the same way rather than silently defaulting to a generic build.

### 0.5 Gate
Do not draft Page 1 (or the standalone image) until every named character has an explicit proportion/build cue, every multi-character pair has a Relative Height Lock row, and any `[Assumed — confirm]` items are surfaced to the user.

## 6. Page default and calibrated defaults

- **Cross-page continuity:** `Continuity From Previous Panel` on the first panel of Page N+1 checks carry-over from the last panel of Page N (persistent state, transient hands/contacts/gaze/expression, set geometry), not only panels within the same page.
- **Multi-page pacing gate (VD):** before laying out a page, VD evaluates story-beat density. Dense multi-beat stories are split across multiple pages (3–4 panels per page) instead of being crowded into one 4-panel page. Record the page split in each page's Page Map.
- **Story-driven shot variety (VD):** vary shot distance, camera height, angle, or framing across consecutive panels based on what just happened and what is happening now. Do not repeat the same default medium shot across adjacent panels unless it is intentional for a deliberate storytelling reason (e.g., comedy, freeze beat, deliberate repetition; note the reason in the spec). Shot variety is checked across adjacent panels within a page **and** across **Page N's last panel → Page N+1's first panel**.
- **Title / cover page rule (VD) — situational, only when requested by the user:** when the user asks for a cover or title page, lock the title lettering text, its placement/typography, and the visual setup beat up front, before writing the fence. The title lettering serializes inside `Scene:` with the exact quoted title string, placement, and typography (e.g., `Scene: title lettering "NIGHT SHIFT" in tall bold white capitals across the top third`). Single-image covers are allowed outside the 3–4 panel story-page default. Never add title lettering unless the user requested it.
- **Panel count:** **3–4 panels per page by default.** **5 panels (3 major + 2 overlapping inserts) is an explicit exception** that must be noted in the Page Map with its reason. Each panel is one timestamp; an insert must answer a storytelling question.
- **Starting defaults (validate in live Grok Imagine tests, not hard laws):** lens choices (35mm / 50mm / 85mm, plus 24mm for wide establishing shots), the position + % layout syntax, and speech bubbles of ≤6 words. Record observed results in the Generation Log.

## 7. Multi-panel layout rules

- State **orientation** and **reading direction** in the layout header, and list the panel cues in that reading order.
- Leave visible **gutters** (e.g., panels sized so a margin remains between them) instead of summing to 100%.
- Mark every insert as **overlapping** and name the region it covers, e.g., `Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of the bottom panel)`, so Grok Imagine does not add an extra row.
- Keep faces, key hands, and speech bubbles out of the region an overlapping inset covers (inset occlusion no-go).

## 8. Per-panel generate-and-composite fallback

Use when a multi-panel % layout drifts (extra row, merged panels, wrong sizes) after retakes, or when only one panel needs a retake:
1. Generate each panel as its own standalone fence (same v2 grammar, same locks for its Panel ID).
   - **Panel aspect ratio** = (page width × panel width %) : (page height × panel height %). Example: a 2:3 portrait page (e.g., 1024 × 1536 px) with a `48% W × 46% H` panel gives (1024 × 0.48) : (1536 × 0.46) ≈ 492 : 707 ≈ **0.70 : 1**; a `96% W × 50% H` panel gives ≈ 983 : 768 ≈ **1.28 : 1**. Choose the closest aspect ratio the generator supports, then crop to the exact panel shape when compositing.
   - Record each panel's derived aspect ratio in the Generation Log.
2. Retake only the failed panel(s); keep accepted panels untouched.
3. Composite the panels into the Page Map layout (positions, %, gutters, overlapping insets) in an image editor or layout tool, then add lettering if bubbles were left blank.
Record the fallback in the Generation Log.

## 9. Panel IDs and historical state

- Every panel has a stable **Panel ID**: `P<page>-<letter>` (e.g., `P01-A`, `P01-B`, `P01-C`, `P01-D`). Standalone images use **`S01`**, `S02` …; supplied reference images used as T20/T21 sources use **`REF-01`**, `REF-02` …. Position cues can change; IDs do not.
- `continuity-locks.md` also holds the **Locked Spatial Layout & Set Geometry** (fixed room/cell/bay order defined in **world space or relative to a named reference viewpoint**, so a reverse camera angle may legitimately flip screen left/right without contradicting the lock; plus physical separation cues and floor/wall anchors) so multi-bay or multi-cell scenes never merge or float; `Scene:` restates the relevant locked anchors in each panel.
- `continuity-locks.md` holds **persistent story state** (wardrobe, persistent marks, persistent props/injuries) in **Applies from / Applies through** ranges that are complete snapshots, plus a **Per-Panel State Delta Log** with explicit **panel-only / persistent** scope. **Transient per-panel state** (hands, contacts, gaze, expression) lives in `panel-specs/`. Earlier panels stay regenerable without overwriting history.

## 10. Spec field → fence field map (orphaned-field audit)

| Spec / bible field | Destination in the prompt fence |
| --- | --- |
| Visible environment, set pieces, background objects | `Scene:` |
| Broader setting anchor | `Location:` (only if distinct from `Scene:`) |
| Light, weather, air | `Atmosphere:` |
| Permanent identity, adult status | `Character:` (verbatim from `visual-bible.md`) |
| Present-state clothes / props | `Clothes:` (from `continuity-locks.md`) |
| Hands (L/R, grip, object, contact) | `Hands:`; cuffed/bound wrists → both wrists AND both visible hands/fingers |
| Locked Spatial Layout & Set Geometry (`continuity-locks.md`) | `Scene:` (concrete restated anchors) |
| Exact contacts, support, weight | `Pose:` (hand contacts may sit in `Hands:`) |
| Head direction (head turn / angle) | `Pose:` |
| Eyeline / gaze | `Expression:` (`, gaze <direction/target>`); `N/A` when no face/eyeline is visible |
| Expression level | `Expression:` |
| Left/center/right placement of characters | `Pose:` of each character (e.g., "standing on the left side of the frame"); shared staging may be stated in `Scene:` only as a non-character anchor |
| Relative height locks | `Pose:` of the shorter/taller character, only when both characters are present ("when A and B both present" line) |
| Step 0 canon planning notes (height in `cm`, era picks) | **outside** the fence only (planning math); never inside `Character:` |
| Speech bubble text | `Dialogue:` |
| Bubble tail_anchor / reading_order / no_go_boxes / blank bubbles | `Dialogue:` (short placement cue after the quoted line, e.g., `— tail to Juno, upper left, clear of faces`); empty bubble space is left by positive staging in `Pose:` |
| Camera plan: viewpoint, angle, height, distance, lens, perspective, crop | `Camera:` |
| Screen direction | `Camera:` only as framing/orientation of the shot; subject facing goes in `Pose:` |
| Focal priority | [Internal QC only] (optionally reflected by crop in `Camera:`) |
| Approved effects (speed lines, suspended debris) | `Scene:` if environmental; `Pose:` if attached to a body |
| Vector (pack: attention / weapon / motion direction) | gaze vector → `Expression:`; body, limb, or weapon direction → `Pose:`; environmental motion (rain, debris streaks) → `Scene:` |
| Focus (pack: sharp/soft focus) | `Camera:` |
| Spatial Anchor Order | order of character blocks in the fence |
| Approved Secondary Locks | the fence field the lock describes (`Clothes:`, `Hands:`, `Pose:`, `Scene:`) |
| Characters Present Only | enforced by which character blocks appear; [Internal QC only] otherwise |
| Limb count check | [Internal QC only]; a positive count constraint may be added only for a predictable failure |
| Beat role, transition, silent (ma) pause | [Internal QC only] |
| Avoid notes (identity / count / proportion bleed) | short positive phrasing inside the relevant field (`Character:`, `Pose:`); [Internal QC only] otherwise |
| Inset occlusion no-go | layout header (overlapping inset cue); [Internal QC only] otherwise |
| Title lettering (cover/title pages, only when requested) | `Scene:` — exact quoted title string, placement, and typography, from the VD title lock |
| Assumptions and suggested dialogue flags | **outside** the fence only (`[Assumed — confirm]`, `[Suggested dialogue — revise/drop?]`) |
| Blush/tears, skin marks, anatomy flags, undergarments (opt-in module) | `Expression:` / `Clothes:` / `Character:` as visible skin/face geometry text (never "level N" shorthand), only when the module is enabled |

## 11. Wording lint

- **Banned continuation phrasing:** `"same as"`, `"as before"`, `"again"`, `"same room"`, `"same <place/outfit/prop>"` (e.g., `"same outfit"`, `"same hallway"`), and **"still" only as sequential continuation** — `"still wearing"`, `"still holding"`, `"still <verb-ing>"`. Valid freeze-frame phrases such as `"holds still"` or `"still water"` are **not** flagged.
- No model-addressed meta-instructions inside fences (`"make sure"`, `"ignore"`, `"maintain identical…"`). **Exception:** the prescribed T20/T21 reference-image directive lines (`"Use the supplied image…"`, plus the PRESERVE/KEEP · CHANGE · FINAL STATE lines) are allowed.
- Never use `"underexposed"` or `"crushed shadows"`.

## 12. QC — two separate gates

### Pre-Gen Prompt QC (before generating; checks what the prompt requests)
Run on the assembled fence: v2.0.2 field order (`Camera:` before `Scene:`; each panel opens with `Camera:` immediately followed by `Scene:`), `Camera:` free of scene details, identity verbatim and `Clothes:` full present state copied in full on every panel/page (no compression), concrete `Expression:`/`Pose:` geometry down to the crop boundary, cuffed/bound wrists describe both wrists and both visible hands/fingers, `Scene:` restates concrete environment (no `"same room"` / `"same <place/outfit/prop>"`), shot variety across adjacent panels, multi-page pacing respected, **Step 0 cast check:** every shown character has an explicit proportion/build cue in `Character:` (no cross-character comparisons, no raw `cm`/`kg`/cup codes), and every pair of characters sharing a panel has a filled Relative Height Lock in `Pose:`; any unconfirmed Step 0 picks are listed under `[Assumed — confirm]` outside the fence, **v2.1 (§4A):** 4-line Pre-Fence Evidence Header printed above the fence with no checkmarks, Multi-Panel fence has exactly N `Camera:` lines, medium front-facing ≤1 per 4-panel page (unless repetition is required), active beats shown at their mid-state instant, whole items hidden by crop/angle/occlusion omitted, prop and damage sizes anchored to landmarks, `Scene:` passes the visual-verifiability test, gaze present in `Expression:` (`N/A` for object-only inserts or rear-view panels with no visible face/eyeline), contacts and support explicit, layout cues + reading direction + overlapping insets, panel count, wording lint, one fence per page.

### Post-Gen Image QC (after generating; checks what the image actually rendered)
Inspect the rendered image panel by panel against the locks: limbs, clothing state, contacts/support, expression and gaze, bubble ownership/placement, proportions, apparent age reads clearly adult, missing hands on cuffed/bound wrists, cropped/missing lower body vs. `Camera:` crop, merged/floating rooms or bays vs. locked set geometry, element mixing, panel positions/% and reading order.

Both gates record **Strengths / Likely failure modes / Recommended fixes**, a verdict `ACCEPT | RETAKE | RE-PLAN`, and the `Corrective Field` (the primary field plus only the fields that physically depend on it).

## 13. File-update rules

- Write each change to its owning file first (`visual-bible.md` = VD, `continuity-locks.md` = SB, `panel-specs/` = VD + SB, `prompts/` = PF), then propagate to dependent files.
- Log every lock change in `continuity-locks.md` with `{date, change, rationale}` and close/open `Applies from / through` ranges instead of overwriting earlier state.
- Keep `TEMPLATE-` files as blank masters; filled pages are saved as `page-XX.md` / `page-XX-prompt.md`.
- Framework Version and Project Version are separate; bump only the one that changed.

## 14. Assumptions & Suggested Dialogue checkpoint (Main handoff, outside the fence)

- Whenever VD, SB, or PF fills in details the user did not specify (e.g., prop or sash colors, whether an item stays on across scenes, exact pose defaults), Main lists them as short **`[Assumed — confirm]`** bullets **outside** the prompt fence, so the user can approve or override them instead of them silently becoming canon.
- Suggested short (≤6-word) dialogue lines **inside** the fence are allowed and encouraged when they strengthen a beat, **as long as** Main flags each added line **outside** the fence with **`[Suggested dialogue — revise/drop?]`** so the user can revise or drop it.
- These notes never go inside the fence (inside fences: image instructions only).

## 15. Completion criteria

A task is complete when: the fence passes Pre-Gen Prompt QC, the owning files and versions are updated, and the copy-ready fence (one per image or page) is delivered with its 4-line Pre-Fence Evidence Header above it, together with any `[Assumed — confirm]` and `[Suggested dialogue — revise/drop?]` notes outside the fence. After generation, Post-Gen Image QC records the verdict.
