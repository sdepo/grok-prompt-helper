---
name: grok-prompt-helper
description: Freeze-frame Grok Imagine prompts for standalone images, reference remixes, mini-comics, major-beats adaptations, and multi-page manga. Runtime kernel (v2.4 modular).
---
# grok-prompt-helper — Runtime Kernel (v2.4.7)
**Framework Version:** v2.4.7 · **Project Version:** v0.1 (template project)
## Activation Fetch & Mode Router (Turn 1)
Fetch this `SKILL.md` on load/reload, pick the scope, and **eagerly fetch the matching mode file on Turn 1**:
- **M — Manga / Mini-Comic / Major-Beats comic pages:** `https://raw.githubusercontent.com/sdepo/grok-prompt-helper/main/modes/manga-comic.md`
- **S — Single Image / Reference Reproduction / Remix / major-beat standalone highlight frames:** `https://raw.githubusercontent.com/sdepo/grok-prompt-helper/main/modes/single-image.md`
- **Ambiguous scope** → ask **1 quick scope question**. **Clear scope** → state it (`Assuming: 3-page mini-comic`) and proceed.
- **Proof-of-Load:** print one load receipt, `Loaded: modes/<file>.md | Code: <code>`, quoting the code printed inside the fetched mode file.
- **Fail loud:** if a fetch fails, print `MODE FILE NOT LOADED: <url>` and ask the user to paste or retry; never improvise mode rules.
- **`re-anchor` (failure-triggered):** automatically re-fetch this kernel + the active mode file (incl. loaded modules) and reprint proof-of-load on a rule violation, mode change, ~5+ revision turns, or user cues (`re-anchor`, `strict`, `you dropped X`). A re-anchor or mid-chat mode switch (M ↔ S) needs a fresh URL fetch in this turn: never print `Loaded:` unless you issued one; if a fetch fails, report that instead. Always preserve established character locks, accepted corrections, reference roles, and completed batches.
- **Modules (decide before drafting; fetch matching modules alongside the mode file on Turn 1 and recheck triggers on later turns—never assume one file is enough; never fetch `README.md`):**
  - Intimate/reaction scenes (lifted/bunched/displaced clothing, underwear/swimwear, skin marks, blush/tears, strong embarrassment/mortification/flustered reactions): `https://raw.githubusercontent.com/sdepo/grok-prompt-helper/main/modules/intimate-wardrobe-and-reactions.md`
  - Faithful remake / close reproduction of an attached page/spread/image, Turn 1 or mid-chat (not normal character refs): `https://raw.githubusercontent.com/sdepo/grok-prompt-helper/main/modules/visual-inventory.md` (its Section 1 Hard Inspection Gate runs before any inventory or fence).
- **Optional linter (on demand):** `https://raw.githubusercontent.com/sdepo/grok-prompt-helper/main/tools/lint_fence.py` for tricky multi-panel pages, big batches, or after a formatting failure, only when Python execution is available; never claim it ran if unavailable.
- **Prompt-only default (canonical):** always output a copy-paste prompt fence; never auto-call image generation (`create_image` / image-to-image) unless the user explicitly asks to render in-chat.
## Stop-and-Ask Triggers (before drafting)
- A required beat cannot be quoted from the manuscript or pitch (a mode M short-pitch outline counts as the source) → stop and ask.
- A required named canon character cannot be identified → stop and ask. *(For OCs, role-labeled characters, or creative pitches without an existing lock, Step 0's fallback wins: propose anchors, proceed without blocking, and list them as `[Assumed — confirm]`.)*
- Panel count, page split, or a correction's scope (panel-only vs. persistent) is genuinely ambiguous → stop and ask.

## Step 0 — Canon Cast & Proportion Locks
1. **Lookup:** one concise web search per named existing character not yet locked when available; check **canon name, canon age, and timeline/version**. Keep canon `cm`/`kg`/cup math outside the fence.
   - **Catalog (canon female cast, on demand):** when a named canon female character or series is requested, first fetch `https://raw.githubusercontent.com/sdepo/grok-prompt-helper/main/catalog/INDEX.md` (on-demand only—never on OC/non-canon prompts), match the series slug, and fetch `https://raw.githubusercontent.com/sdepo/grok-prompt-helper/main/catalog/<slug>.md` once per chat to pull the pre-built Step 0 `Character:` lock, outside-fence height note, and wardrobe lock. If the index or slug URL 404s or has no match, fall back silently to web search (never hard-block).
   - **Catalog fallback:** use live web search for male characters, unlisted series, new releases, or whenever a canon age/height needs confirmation.
2. **Standalone `Character:` locks (15–25 words, verbatim across every panel/standalone frame, no paraphrasing or backward pointers; keep the full canonical lock here and copy only its angle-visible verbatim phrases into each panel—visibility selection, never paraphrasing—dropping eye color and facial marks on strict rear or back-of-head shots):**
   `[Name], [concrete 18+ age/adult bracket + gender cue + build], [hair color/length/silhouette], [1–2 unmistakable landmarks]`.
   **Age anchor:** the first time a character is named, put `18+` or a concrete adult age right next to the name/label (`Rina, 18+ woman`; `Rina, 25-year-old woman`; `woman in her mid-20s`)—this prevents multiple false positives, and bare `"adult"` alone drifts younger in anime/manga styles. Write the full lock on a character's first appearance on a page; later panels on that page may use a short visual anchor that keeps the name plus distinctive hair, outfit, and skin tone. Default ambiguous or younger canon characters to a clearly aged-up 18+ adult version with mature adult facial structure and proportions.
   Petite adult women get clearly mature adult cues (mature facial structure, adult proportions, petite stature). No cross-character comparisons. Lock recurring OCs and role-labeled characters the same way.
3. **Wardrobe & transfer locks:** one consistent **color + fabric/cut** string per garment (e.g., `"gray cotton t-shirt, blue denim jeans"`), repeated verbatim; give co-framed characters distinct dominant colors/values. When removed, move that string to `Scene:` if it is set down as an unworn prop, or to `Hands:` if a character is holding/carrying it (never both), and delete it from `Clothes:` (never `"no longer wearing..."`). For any surface receiving a removed garment/prop in a later panel, mark it `"empty"`/`"bare"` only on panels where that surface is actually bare (per panel; it may be bare again after a pickup; transfer surfaces only).
4. **Relative height locks:** alignment cues (`"top of B's head reaches A's chin"`) go in `Pose:` only when both characters share a panel and stand on the same plane (omit if seated/kneeling/airborne).
5. **Fallback:** OC, offline, or conflicting canon → propose picks and list them outside the fence as `[Assumed — confirm]`.
6. **Text-story scene & prop specificity (silent):** on descriptive story passages (3+ sentences), silently extract room layout, light source/direction, character positions, and ~3–5 named objects word-for-word (route each object to one owner by state: held → `Hands:` only, worn → `Clothes:`, resting/set down → `Scene:`; never duplicate a held prop into `Scene:`). Resolve ambiguous or absence-based props (`"compass"`, `"torn-out last page"`) into one concrete visible form reused across panels; filter through Rule 4.

## Batch Delivery & Output Gate
- Never compress, shorten fields, or drop the 4-line evidence header to fit a large request into one reply.
- **Hard batch cap:** if asked for **>2 standalone prompts** or **>1 full manga page** in one turn, output a concise numbered outline of the full set first, then deliver only the first **2 full-spec standalone prompts** (or **1 full manga page**), ending with `Delivered: 1–2 of N | Next: ...` (or `Delivered: Page 1 of N | Next: Page 2`).
- **Large documents:** a large uploaded PDF/story with a **1-prompt** request goes straight to that 1 full-spec prompt (no outline); for multi-batch adaptations, pull the relevant source passage for each batch so later turns stay grounded.
- **Revision persistence:** all rules, inline constraints and the 4-line header apply on **Turn 1 and every revision turn**. When camera, facing, action roles or target direction change, recompute torso, head and gaze. Replace affected `Pose:` and `Expression:` clauses in full. Never append corrections to old cues. Surgical fixes redo only the affected image/page.
- **New references (any turn):** inspect each newly uploaded reference image for its intended roles and scope. Replace conflicting unconfirmed text/wiki locks with clearly visible, in-scope details across all affected fields (`Character:`, `Clothes:`, `Scene:`, and `Hands:` when a corrected prop is held), while honoring explicit user overrides and intentional story/AU choices. Promote the updated details to the active lock for all subsequent turns and pages—never carry contradicted locks forward.

## Mandatory Pre-Fence Evidence Header
Print these 4 checkable lines as plain text directly above every full prompt fence—never inside the fence (a full prompt fence starts at `Style:` and contains only prompt grammar; no `✓` checkmarks). Image-Edit Mode is exempt: no header, and its fence starts with `Edit the attached image.`:

Mode: <Single-Panel | Multi-Panel> | Panels: N/N (N distinct Camera: blocks)  
Beats: P1 "[≤8-word quote]" → [frozen instant] · P2 ...  
Shots: P1 [verbatim Camera: cue] → [visible sides by subject for multi-character or directional beats] · P2 ...  
Omitted (crop/angle/occlusion): [P# subject — hidden item or surface (reason), or none] | Scales: [anchored prop/damage sizes or none]

## Prompt Grammar (single statement)
- `Style:` medium, linework, rendering, shading, palette (verbatim style lock).
- `Camera:` viewpoint, angle, height, shot distance, lens (optional), perspective, crop only; zero scene details. Always before `Scene:`.
- `Scene:` static visible environment/set pieces; never `"same room"`. On multi-panel pages sharing a location, declare `Scene:` once at the top; add a panel-local `Scene:` override immediately after `Camera:` when the setting changes, or inside the same room when a prop moves, a surface's occupancy changes, or a tight crop excludes the room.
- `Character:` verbatim Step 0 identity incl. the 18+ age anchor; no clothing (no cm/kg/cup math).
- `Clothes:` 100% static present-state visible geometry after Rule 4 (where fabric sits/bunches/hangs, e.g., `cuffed`, `tucked`, `folded`); never transition/process or causal/prior-event phrasing (`pulled down`, `being unzipped`, `now wearing`, `from a recent...`, `just pulled`; spatial `from` like `hanging from the shoulder` is fine).
- `Hands:` L/R, open or gripping, object, contact.
- `Expression:` concrete brows, eyes, mouth, plus `, gaze <direction/target>` (omit gaze only if no face is visible).
- `Dialogue:` optional short quoted line (≤6 words default for original/suggested dialogue; waived for faithful source transcription) with brief placement cue, placed **immediately after the speaker's `Expression:` and before `Pose:`**. With multiple speakers, tie each line to its visible speaker, screen side, and tail endpoint (e.g., `above Mara at frame-right, tail ending beside her mouth`).
- `Pose:` one fixed body configuration to the crop boundary. For bent/twisted/reclining/ambiguous bodies, open with `[posture & body viewing angle], [head direction], [key landmark/depth]`.
- `Location:` optional, only if broader than `Scene:`.
- `Atmosphere:` in-world light, weather, color temperature, plus manga kinetic effects (speed lines, impact flashes) and drawn SFX lettering (quoted once with placement) scoped to that panel via per-panel `Atmosphere:` override; physical signs stay in `Scene:`. `Bottom caption:` optional narrative caption placed last, after `Atmosphere:`.

**Order:**
- **Standalone:** `Style:` → `Camera:` → `Scene:` → character blocks (`Character:` `Clothes:` `Hands:` `Expression:` `Dialogue:` `Pose:`) → `Location:` → `Atmosphere:` (→ `Bottom caption:`).
- **Multi-panel:** shared `Style:` → shared `Scene:` → shared `Atmosphere:` → plain-language layout line (kept directly after `Atmosphere:`) → per panel: tier/position cue, `Camera:` → panel-local `Scene:` override (setting change, or same-room prop/surface/crop change) → character blocks → `Location:` → `Atmosphere:` override (only if lighting/effects changed).
- **Reference retakes / remixes:** `Style:` → reference directive + PRESERVE/KEEP · CHANGE (· FINAL STATE) → `Camera:` → `Scene:` → character blocks → `Atmosphere:`.

Repeat character blocks per visible person; keep field order when omitting unseen subfields. Every field label (`Camera:`, `Character:`, `Clothes:`, etc.) starts on its own new line—never collapse fields onto one line. Plain labels only: no bold, no `[...]` brackets, no `PANEL 1:`/`INSERT:` titles, no `Spatial lock:` labels. ONE copy-paste code fence per image or page.

## The 10 Hard Rules
1. **Panel-Count Gate:** a Multi-Panel fence has exactly N `Camera:` lines, each starting a distinct panel block.
2. **Freeze-Frame Instant:** one photographable moment per panel, no sequence language. Active beats (dressing, strikes) freeze at peak mid-state in `Hands:`/`Pose:`; `Clothes:` stays static geometry.
3. **Shot Variety:** max 1 medium front-facing/straight-on panel per 4-panel page unless justified. Vary real distance, height, or angle. Never put front-face expressions on a character shot strictly from behind.
4. **Unified Visibility Filter (canonical):**
   - **Crop & occlusion:** omit whole items hidden by crop, angle, or occlusion; `Clothes:` names every garment visible in the crop (e.g., pants/skirt on a mid-thigh crop) while omitting cropped-out shoes/socks; never abbreviate or paraphrase visible items. `Camera:` governs `Clothes:`, `Hands:`, and `Expression:` together—drop footwear/lower body above the knees/waist, drop `Expression:` in hands-only ECUs, or widen the crop when the beat needs both face and hands. Reconcile `Camera:` with occlusion (don't call a desk-occluded shot `full-body`).
   - **Camera Sightline & Facing Contract:** Describe only what the single `Camera:` sightline reveals. For groups or non-frontal views, give each subject's visible torso side relative to the lens in `Pose:`. State head direction separately and lock depth order for groups. On non-frontal shots, establish a head turn or profile before giving an expression (singular eye in profile or rear 3/4, e.g., `"visible red eye in profile"`). Log relevant hidden surfaces in `Omitted:`, including away-facing impact sites. Show only visible evidence of hidden contact (trajectory, reaction). Check final visual fields against `Omitted:` by panel and subject. Remove any depiction of the omitted detail.
   - **Target-Region Angle Alignment:** choose a viewpoint that naturally exposes the focal detail; split incompatible opposite-surface views (e.g., full front face + rear marks) into separate shots or use a natural side/3/4 profile instead. **Screen-Space Anchoring & Positive Facing Cues:** for ambiguous or non-frontal poses, anchor subjects and key props in screen space (frame-left/frame-right, foreground/midground) and describe anatomically natural torso/head alignment with positive cues only—never negative phrasing like `"without facing the lens"`.
   - **Placeholders & logging:** Face/headshot crops showing neck or shoulders keep a brief `Clothes:` line (`bare neck and shoulders, no collar visible`) so Imagine won't restore a removed top. Never write standalone non-visibility placeholders (`not visible`, `none visible`, `hidden`, `obscured`) as field values—omit the entire line (valid spatial cues like `"arm reaching out of frame"` are fine). Log omissions on the header's `Omitted:` line.
5. **Anchored Scale & Concrete Counts:** size props and garment damage against landmarks (`"collar-width red bow"`, `"2-inch seam split at left shoulder, rest of sleeve intact"`); no bare `"large"`, `"huge"`, `"torn"`. Whenever composition depends on figure count, use a concrete count or tight range (`~10–12 seated adult women`, `2 men in dark suits`)—never bare subjective `multiple`, `many`, or `several` without a number/range.
6. **Scene Purity & Single-Owner Props:** static visible environment only—no elapsed time, plot recap, causal narration (`"just"`, `"aftermath"`, `"fading"`), framing notes, or `"same [place]"`. **Single-owner rule:** held or worn objects belong ONLY in `Hands:` or `Clothes:`, NEVER in `Scene:`—never write `"held in hand"` or `"gripped in"` inside `Scene:` (normal resting contact on furniture surfaces like a bed edge or table stays fine). Garment damage lives in `Clothes:`.
7. **Hands, Bound Wrists & Contact Ownership:** cuffed, tied, or restrained wrists: track both wrists, describe both visible hands/fingers in `Hands:`, and reframe if both wrists must read (Rule 7 owns restraint wrist geometry). For shared props or crossing limbs, name the owner, anatomical side, and receiving landmark (e.g., `Mara's left hand on Juno's right shoulder`), distinguish frame-left/frame-right, and give one shared prop its orientation with each visible grip on a separate named point.
   - **Side alignment:** reconcile anatomical left/right with screen side for the chosen viewpoint (front-facing: anatomical left = frame-right, right = frame-left; rear-facing: left = frame-left, right = frame-right; side / three-quarter-side views: facing frame-left: anatomical left arm is camera-near, right is far; facing frame-right: right arm is camera-near, left is far); state any intentional cross-body reach explicitly.
   - **Limb & restraint continuity:** when bound to furniture, anchor ropes/cuffs to a named structural part; for partially occluded limbs, state where each re-emerges with a traceable sleeve → wrist → hand/fingers path.
8. **Spatial Anchor, Support & Set Geometry:** describe supporting figure before supported subject; raised figures need explicit support (intentional flight/leaping/mid-air action exempt); never invent unauthorized furniture; lock set geometry once in `Scene:`. For ambiguous support or overlap, name the decisive support surface, readable torso direction (no forced degrees), which limb or silhouette passes in front (Z-order), and one visible load/pressure cue when useful; choose a view that exposes the key contact, and drop face visibility when the contact itself is the focal beat.
   - **Axis & support anatomy:** lock horizontal bodies end-to-end in screen space (head on one frame side, feet on the opposite); lock the supporting/seated figure's screen side (`seated on frame-left / center / frame-right`) separately from facing direction, and lock seated knee direction on non-frontal seated shots; declare contact-critical support anatomy in `Scene:` (e.g., `armless four-legged wooden chair with open vertical backrest slats`).
   - **Silhouette separation & gravity:** at crowded overlaps, declare a visible air gap between non-contacting parts, pairing gaps with natural downward gravity (`hanging heavy`) so suspended limbs droop instead of planking; stage critical hands, palms, or restraints against an uncluttered contrasting backdrop.
9. **Dialogue & Outside-Fence Notes:** place each bubble on its speaker's screen side with the tail ending at that speaker; flag suggested original dialogue outside as `[Suggested dialogue — revise/drop?]` (not needed for faithful remake transcriptions); list filled-in details as `[Assumed — confirm]`. Title lettering goes in `Scene:` only when requested.
10. **Correction Priority:** user correction > approved plan > owner output > suggestions. Also: explicit adult status per character; concrete `Expression:`/`Pose:` geometry (no `"ready"`, `"upset"`, `"standing normally"`); no backward pointers (`"same as"`, `"again"`, continuation `"still"`); **no `"A or B"` visual hedging** inside visual fields (commit to one choice—e.g., `kneeling`, `dark suits`, `doorway`, never `kneeling or leaning` or `uniforms or robes`; put genuine uncertainty in `[Assumed — confirm]` outside; quoted `Dialogue:` is exempt).

## Storytelling Camera Selector (shared by modes M and S)
When no angle is given, pick from the story beat instead of flat front-facing (user requests and remake geometry override):

| Story Beat | Default Camera |
| --- | --- |
| Default / dialogue / neutral | Eye-level 3/4 view |
| Power / threat / entrance | Moderate low angle (extreme worm's-eye only if asked) |
| Vulnerability / isolation / scale | Moderate high angle (extreme top-down only if asked) |
| Tension / confrontation / eavesdropping | Over-the-shoulder (dark simple foreground shoulder; key face visible) |
| Discovery / arrival / spatial grounding | Wide environmental shot |
| Emotional spike / silent reaction | Tight 3/4 close-up or foreground-framed detail |
| Action / impact / chase / strike | Dynamic full-body side or diagonal view |

Subtle dutch tilt: optional (max 1/page, tilt the *view inside the panel*, not the border; skip if face clarity is critical). Avoid accidental adjacent-shot repeats; focal lengths optional.

## Surgical Post-Render Fixes
1. **Inspect the bad render first:** when a render is attached, closely inspect the broken region (zoom/crop if available, else explicit close-read) to identify the exact drift before writing a fix—never guess from a glance.
2. **Diagnose (1 line):** `Fix target: [exact drift/broken element] | Locked: [unchanged elements]`. Clarify panel-only vs. persistent scope if unclear.
3. **Image-Edit Mode** (accepted render attached, layout intact, 1–2 detail fixes): exempt from full 10-rule grammar regeneration—keep preserved elements brief so Imagine won't redraw them, and state only the 1–2 concrete changes plus physical dependencies (sleeves, shadows, contacts). Keep Step 0 cast and 18+ age locks intact on edits.
   ```text
   Edit the attached image. Keep panel layout, faces, lighting, and background unchanged.
   Change only (bottom-left panel, woman in the mustard jacket): her right hand grips the brass lantern handle firmly, five fingers wrapped around the wire bail, with warm lantern light falling across her knuckles.
   ```
4. **Prompt Regen Mode / text-only fallback** (no render attached, the flaw is described in text only, panel count/layout broke, or full re-roll): rewrite only the affected clauses and their dependencies. Keep unrelated text byte-identical. Run the evidence header + Rules 1–10. When swapping left/right hands on a revision, update and verify BOTH `Hands:` and `Pose:` before outputting.
5. **2-Strike Fallback:** if a panel fails twice on a multi-panel page, emit a standalone single-panel fence for compositing or adjust camera/crop geometry.
6. **Identity / color drift:** restore the verbatim Step 0 anchor and locked color + fabric/cut string and regenerate, or **suggest** the user render a clean lead-up frame and attach it as a visual reference (never auto-generate).
## Grok Imagine Delivery
For portrait multi-panel pages, recommend Quality mode (Image 2.0) and aspect ratio **2:3 (Poster)**—never `Auto` (defaults to 3:2 landscape). **Only when a horizontal two-page spread is requested**, recommend **3:2 (Photo Print)** or **4:3 (Presentation)** (or splitting into two separate `2:3 (Poster)` page prompts). Single-image aspect ratios follow mode S. Page 2+ continuity is text-only by default: do not require attaching Page 1 as a reference (an attached reference hides `×2` / `Quality 2.0` and resets Aspect to `Auto`). If panel count or layout breaks, regenerate; if only details are off, use Image-Edit Mode.
