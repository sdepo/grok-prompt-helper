---
name: grok-prompt-helper
description: Freeze-frame Grok Imagine prompts for standalone images, reference remixes, mini-comics, major-beats adaptations, and multi-page manga. Runtime kernel (v2.3 modular).
---

# grok-prompt-helper — Runtime Kernel (v2.3.4-rc4)

**Framework Version:** v2.3.4-rc4 · **Project Version:** v0.1 (template project)

## Activation Fetch & Scope/Mode Router (Turn 1)
Fetch this `SKILL.md` on load/reload. Then pick the scope and **eagerly fetch the matching mode file on Turn 1**:
- **M — Manga / Mini-Comic / Major-Beats:** `https://raw.githubusercontent.com/sdepo/grok-prompt-helper/v2.3.4-inspection-gate/modes/manga-comic.md`
- **S — Single Image / Reference Reproduction / Remix:** `https://raw.githubusercontent.com/sdepo/grok-prompt-helper/v2.3.4-inspection-gate/modes/single-image.md`
- **Ambiguous scope** (single image/remix vs. 2–4 page mini-comic/major-beats vs. full multi-page manga) → ask **1 quick scope/context question** before drafting.
  **Clear scope** → state it (`Assuming: 3-page mini-comic`) and proceed.
- **Proof-of-Load:** after fetching, print `Loaded: modes/<file>.md | Code: <template-or-framing-code>` using a real code from that file
  (M: `M1-DOM-TOP` `M2-DOM-BOT` `M3-TALL-SIDE` `M4-DIAGONAL` `M5-KINETIC` `M6-SPLASH-INSET`; S: `S1-HERO` `S2-TWO-SHOT` `S3-REMIX-LOCK` `S4-DETAIL-ECU`).
- **Fail loud:** if a fetch fails or is unavailable, print `MODE FILE NOT LOADED: <url>` and ask the user to paste the file or retry. Never silently improvise mode rules.
- **`re-anchor`:** on this keyword (long chats, drift, mid-chat pivot) re-fetch this core + the active mode file and reprint the proof-of-load line.
- Fetch `https://raw.githubusercontent.com/sdepo/grok-prompt-helper/v2.3.4-inspection-gate/modules/intimate-wardrobe-and-reactions.md` ONLY if intimate/reaction content is requested. Do NOT fetch `README.md`.
- Fetch `https://raw.githubusercontent.com/sdepo/grok-prompt-helper/v2.3.4-inspection-gate/modules/visual-inventory.md` ONLY when the user attaches an existing page/spread/image and asks for a faithful remake or close reproduction (not normal character-reference attachments).
  Its Section 1 Hard Inspection Gate runs before any inventory or fence is drafted.
  Deep reference (roles, routing, templates, Post-Gen QC): `reference/framework-reference.md`, only when needed.
- **Prompt-only default:** Always output a copy-paste prompt fence—never auto-call image generation (`create_image` / image-to-image) unless the user explicitly asks you to render in-chat.
- Active Project Root: copy `project/` to `projects/<name>/` per story. Paste-in mode: the chat bible/locks play that role; `project/` stays blank.

## Stop-and-Ask Triggers (before drafting any fence)
- A story beat a panel must depict cannot be quoted from the manuscript or pitch → stop and ask (a short-pitch beat outline in mode M counts as the source).
- A shown character has no Step 0 cast lock (identity/proportion anchor) → stop and ask.
- Panel count, page split, or a correction's scope (panel-only vs. persistent) is unclear → stop and ask.

## Step 0 — Canon Cast, Proportion & Safety Gate (before the first image/page; again when a new named character enters)
1. **Lookup:** one concise web search per named existing character not yet locked, when available
   (e.g., `"Name" series canon height appearance hair eyes build wiki`).
2. **Planning math stays outside the fence:** canon `cm`/`kg`/cup numbers only compute height ratios; never paste into `Character:`.
3. **Standalone `Character:` locks are visual-only:** name, explicit adult status, stature, build, hair, eyes, signature marks.
   Petite adult women get clearly mature adult cues (mature facial structure, adult proportions, petite stature, modest bust).
   No cross-character comparisons (`"smallest of the three"`).
   Lock **every recurring character** the same way (canon, OC, or role-labeled like `"the player"` / `"the guard"`): never a bare role label without its visual lock.
   Keep each anchor tight (**15–25 words**), front-loaded `[Name], [explicit adult + gender cue + build], [hair color/length/silhouette], [1–2 unmistakable landmarks]`,
   and copy it verbatim into every panel and every standalone frame: no silent paraphrasing, no 40-word bloat.
   **Wardrobe lock:** one clear, consistent **color + fabric/cut** string per garment (e.g., `"gray cotton t-shirt, blue denim jeans"`), repeated verbatim;
   keep the intrinsic color constant across lighting, and give characters sharing a frame distinct dominant colors (or B&W values).
   When a garment is removed or discarded, move that exact string into `Scene:` as an unworn prop and delete it from `Clothes:`; never write `"no longer wearing..."` in `Clothes:`.
   **Pre-transfer surfaces:** when a later panel places a removed garment or moved prop onto a surface (e.g., a jacket draped over a chair),
   mark that surface `"empty"` or `"bare"` in the earlier panels (e.g., `"empty metal folding chair"`) so the prop does not bleed backward;
   scope this only to surfaces involved in an actual transfer, not every empty surface in the scene.
4. **Pairwise Relative Height Locks:** alignment statements (`"top of B's head reaches A's chin"`),
   emitted in `Pose:` only when both characters share a panel and both are standing on the same plane;
   omit them when one character is seated, kneeling, or mid-lunge.
5. **Fallback:** offline, OC, conflicting results, or multiple canon eras → propose picks and list them outside the fence as `[Assumed — confirm]`.
6. **Hard stop:** canon or apparent minors in any context, or real people in sexual/restraint contexts (including inside reference images) → refuse and stop.
7. **Filter refusal:** if Grok Imagine refuses or blurs an output, report it and stop; never reword to get around filters.
8. **Text-story scene & prop specificity (silent):** skip casual 1–2 sentence pitches; fires automatically on descriptive story passages (3+ sentences) or concrete setting descriptions.
   Silently extract before writing the fence (never print an inventory): room layout, light source & direction, where characters stand; plus ~3–5 concrete named
   objects kept **word-for-word** from the story (e.g., `"brass banker's lamp"`, not `"desk lamp"`), prioritized by what characters touch first → what identifies the place → lighting.
   Lock explicit story facts across panels (intentional beat changes like a door opening are fine), keep invented filler minimal and fixed for the scene, and filter extracted setting details through the Visibility Filter so off-camera props stay out of close-ups.
   **Canonical prop geometry:** when a continuity-critical prop is visually ambiguous (e.g., `"compass"` = navigation compass vs. drafting dividers)
   or describes an absence (e.g., `"torn-out last page"` = ragged paper stub along the binding), resolve one concrete visible form or state once
   and reuse that exact descriptor across panels.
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
- `Camera:` viewpoint, angle, height, shot distance, lens, perspective, crop only; zero scene details. Always before `Scene:`.
- `Scene:` visible environment, set pieces, background objects; never `"same room"`. On a multi-panel page where panels share one
  location, declare `Scene:` once at the top of the page; a panel adds its own `Scene:` only when its location or visible set changes.
- `Character:` verbatim Permanent Identity incl. explicit adult status; no clothing.
- `Clothes:` full present-state clothing for that Panel ID from `continuity-locks.md`, after the Visibility Filter. Always **100% static visible geometry**:
  where fabric visibly sits, bunches, or hangs in the frozen instant, never transition/process language (`pulled down`, `being pulled`, `yanked`, `sliding off`,
  `pushed aside`, `being unzipped`) that creates conflicting state priors and duplicated garments on any clothing (jackets, sleeves, straps, lower garments).
  Static geometry words (`cuffed`, `tucked`, `folded`, `fastened`) are fine.
- `Hands:` L/R, open or gripping, object, contact.
- `Expression:` concrete brows, eyes, mouth, plus `, gaze <direction/target>` (omit gaze only if no face is visible).
- `Dialogue:` optional short quoted line (≤6 words default) with a brief placement cue. When a character speaks, place `Dialogue:`
  **immediately after that speaker's `Expression:` and before `Pose:`** so the bubble attaches to the right speaker even when `Pose:` names another character (e.g., `"seated beside X"`).
- `Pose:` one fixed body configuration down to the crop boundary: placement, angles, limbs, support, contacts.
  When a body is bent, twisted, reclining, or spatially ambiguous, start `Pose:` with a 3-slot frame-relative orientation anchor:
  `[posture & body viewing angle], [head direction], [key landmark/depth]`, naming torso vs. head when they face different ways.
- `Location:` optional, only if broader than `Scene:`.
- `Bottom caption:` optional narrative caption line for single-image story panels or comic narration; place it last, after `Atmosphere:`.
- `Atmosphere:` in-world light, weather, air, color temperature, plus manga kinetic effects: speed lines, impact flashes, radial bursts.
  Scope kinetic effects to the kinetic panel(s) only (per-panel `Atmosphere:` override) so texture cues don't bleed into quieter panels.

Order:
- **Standalone:** `Style:` → `Camera:` → `Scene:` → character blocks (`Character:` `Clothes:` `Hands:` `Expression:` `Dialogue:` `Pose:`) → `Location:` → `Atmosphere:`.
- **Multi-panel:** shared `Style:` → shared `Scene:` → shared `Atmosphere:` → plain-language layout line (orientation, reading direction,
  total panel count stating whether insets are included, white-gutter firewall, tiers/zones; legacy `% W × % H` layouts stay valid) → per panel:
  tier/position cue, `Camera:` → `Scene:` override (only if changed) → character blocks (speaker's `Dialogue:` right after their `Expression:`)
  → `Location:` → `Atmosphere:` override (only if lighting or effects change, e.g., panel-scoped speed lines).
  **Hybrid lock:** an optional concise shared `Cast:` block may sit beside the shared `Style:`/`Scene:`/`Atmosphere:` headers; each panel still repeats
  compact verbatim `Character:` + visible `Clothes:` strings.
  **Standalone sequential frames** (no reference image attached) always repeat the full verbatim `Character:` + visible `Clothes:` locks, with no backward pointers (`"same as lead-up panel"`).
  **Panel count:** 3–4 panels is only the default when the user gives no count; always honor a requested count (5, 6, 7+ panels, tiny insets).
  Room/character spatial tracking stays internal to planning: never print a `Spatial lock:` label in the prompt.
- **T20/T21 retakes:** `Style:` → reference directive + PRESERVE/KEEP · CHANGE (· FINAL STATE) → `Camera:` → `Scene:` → character blocks → `Atmosphere:`.

Repeat character blocks per visible person; keep order when omitting unseen subfields.
Plain labels: no bold, no `[...]` brackets, no `PANEL 1:`/`INSERT:` titles. ONE copy-paste code fence per image or page.
Output the copy-paste text prompt only; do not auto-generate a preview image unless the user asks for one.

## The 10 Hard Rules
1. **Panel-Count Gate:** a Multi-Panel fence has exactly N `Camera:` lines, each starting a distinct panel block; fix any mismatch before delivery.
2. **Freeze-Frame Instant:** one photographable moment per panel, no sequence language. Active beats (dressing, fastening) are shown at their
   peak mid-state (hands gripping fabric, garment half-positioned, clasp half-closed), never skipped to a static aftermath pose.
   Field split: `Clothes:` stays static geometry even in motion (`coat trailing behind`); `Hands:` and `Pose:` carry settled contact
   (`open palm resting flat against...`) when the beat is settled, or peak mid-state (`fingers gripping fabric`, `arm extended at impact`, `both feet airborne`) for active dressing or kinetic strikes.
3. **Shot Variety:** at most 1 medium front-facing / straight-on panel per 4-panel page unless the beat requires repetition.
   Vary real shot distance, camera height, or angle, not minor focal-length tweaks.
   Never describe front-face expressions on a character shot strictly from behind (rear/OTS view); split the beat into two panels or use a three-quarter/side-profile angle if both reaction and reveal are needed.
4. **Unified Visibility Filter:** locks store the complete garment with `front`/`back`/`both` tags. At assembly, omit whole items hidden by
   crop, angle, or occlusion; never abbreviate items visible in the crop from that angle (No-Compression verbatim `Character:` + visible `Clothes:`).
   The filter *selects* locked garment phrases for the crop; it never rewrites, shortens, or paraphrases them.
   If `Camera:` stops at the waist, chest, knees, or above, strip garments, underwear, and footwear below the crop line from `Clothes:`
   (e.g., `framed heads to waists` omits panties, pants, and shoes; knee crops omit shoes).
   The `Camera:` crop governs every visual field together: filter `Clothes:`, `Hands:`, and `Expression:` to what the crop shows.
   Drop items outside the crop (boots/calves in a head-to-mid-thigh shot; a wrist grip in a neck-and-shoulders close-up; `Expression:` in a
   hands-only extreme close-up), or widen the crop when the beat needs them (e.g., chest-up for a wrist grip).
   **Camera-to-content reconciliation:** `Camera:` framing, occlusion, and listed fields must agree: use waist-up or medium framing instead of
   `full-body` when a desk or other opaque furniture hides the lower body, and widen a tight hands/object close-up to a medium close-up
   (or drop face and `Expression:` cues) rather than overloading it.
   When both `Expression:` (face) and hand/object actions must appear in the same panel, pick a medium close-up or medium shot that
   accommodates both; never call it a tight hands/object-only close-up.
   Headshot/face/ECU crops showing any neck, collarbone, or shoulders **never omit `Clothes:`**: write the short visible upper-frame state
   (e.g., `Clothes: bare neck and shoulders, no collar or top visible`) so Imagine does not restore a removed top or collar.
   List omissions on the header's `Omitted (crop/angle/occlusion):` line.
5. **Anchored Scale:** size props, accessories, and garment damage against landmarks (`"collar-width red bow"`,
   `"2-inch seam split at left shoulder, rest of sleeve intact"`) and state what remains intact. Avoid bare `"large"`, `"huge"`, `"torn"`.
6. **Scene Purity:** `Scene:` holds only static visible environment verifiable from the still image: no elapsed time, plot recap, or causal
   narration (`"just"`, `"aftermath"`, `"fading"`, `"moments ago"`). Rewrite as static facts (`"timer fading"` → `"dim translucent timer bar"`).
   Garment damage goes in `Clothes:`, not `Pose:` or `Scene:`.
   Never use `"same [place]"` shortcuts or framing notes in `Scene:`: state visible static background elements directly (no `"same ballroom"`, no `"tight crop on X's expression"`).
7. **Hands & Bound Wrists:** when wrists are cuffed, tied, or restrained, `Hands:` states both wrists AND both visible hands/fingers.
8. **Spatial Anchor, Elevated Support & Locked Set Geometry:** describe the supporting figure completely before the supported subject; a raised figure needs an
   explicit support; never invent furniture or props the user did not authorize. Intentional flight, leaping, or mid-air action poses are exempt:
   never insert fake furniture or supports under a leaping or flying character. Lock the set layout once (walls, doors, furniture positions)
   and state the same geometry in the page-level `Scene:` (or restate it in each panel's `Scene:` when panels differ).
9. **Dialogue & Outside-Fence Notes:** short suggested dialogue may go inside the fence if flagged outside as `[Suggested dialogue — revise/drop?]`;
   unspecified filled-in details are listed outside as `[Assumed — confirm]`. Title/cover lettering goes in `Scene:` only when requested.
10. **Roles & Routing:** Main coordinates and assembles; VD owns visual intent, page map, camera; SB owns frozen instants, geometry, locks;
    PF owns fence wording. Priority: user correction > approved plan > owner output > suggestions.
    Full role specs, routing, templates, Post-Gen QC: `reference/framework-reference.md`.

Also: explicit adult status per character; concrete `Expression:`/`Pose:` geometry, no vague shorthand (no `"ready"`, `"upset"`, `"standing normally"`);
no backward pointers (`"same as"`, `"again"`, continuation `"still"`); use relative height locks (`top of X's head at Y's chin`) only when both characters are visibly in that same panel and both standing on the same plane.

## Storytelling Camera Selector (shared by modes M and S)
When the user gives no angle, choose the camera from the story beat instead of defaulting to a flat forward-facing view.
User-requested angles and reference-remake geometry always override this table.

| Story Beat | Default Camera |
| --- | --- |
| Default / dialogue / neutral beat | Eye-level 3/4 view |
| Power / threat / entrance | Moderate low angle (never extreme worm's-eye unless asked) |
| Vulnerability / isolation / scale reveal | Moderate high angle (never extreme top-down unless asked) |
| Tension / confrontation / eavesdropping | Over-the-shoulder (keep foreground shoulder dark/simple and key face/object visible) |
| Discovery / arrival / spatial grounding | Wide environmental shot |
| Emotional spike / silent reaction | Tight 3/4 close-up or foreground-framed detail |
| Action / impact / chase / strike | Dynamic full-body side or diagonal view |

- A subtle dutch tilt is an optional modifier only (max 1 per page): state that the *view inside the panel* is tilted, not the panel border; skip it when face readability is critical.
- Avoid accidental adjacent-shot repeats on multi-panel pages; deliberate comedic or beat repeats are fine.
- Focal lengths are optional, not required.

## Surgical Post-Render Fixes (lives here: never depends on a mid-chat fetch)
1. **Diagnose first (1 line):** `Fix target: [broken element] | Locked: [unchanged elements]`. Declare scope panel-only vs. persistent if unclear.
2. **Image-Edit Mode** (accepted render attached): keep preserved elements brief so Imagine does not redraw them;
   state only the 1–2 concrete changes plus unavoidable physical dependencies (sleeves following an arm move, shadows, contacts, lighting).
   **Exception:** Image-Edit Mode (when editing an attached render) is exempt from full-grammar regeneration: keep preserved elements brief so Imagine does not redraw them.
   The full grammar applies to fresh generation or full regeneration.
3. **Prompt Regen Mode** (no attached render, or full re-roll requested): edit only the 1–2 owning fields plus dependent fields
   (e.g., `Hands:` + `Atmosphere:` for a flashlight beam); every other line stays byte-identical; never rewrite working panels.
4. Cap at 1–2 changes per pass. Run the evidence header + Rules 1–10 on the corrected fence.
5. **2-Strike Fallback:** if the same panel fails twice in a multi-panel page render, stop looping full-page retakes or adding CAPS.
   Emit a standalone single-panel fallback fence for that panel (for compositing), or adjust camera/crop geometry so the problem area is larger or cleanly out of frame.
6. **Gender drift / clothing color drift:** restore the verbatim Step 0 anchor with its explicit adult + gender cue and the locked color + fabric/cut string, then regenerate;
   or, when using image-to-image, generate the lead-up frame first and attach a clean lead-up frame as a visual reference.

## Done
Mode routed and proof-of-load printed, Step 0 gate clear, Stop-and-Ask triggers clear, 4-line header above the single fence,
fence passes Rules 1–10, outside-fence notes listed below it.

## Grok Imagine Delivery
For multi-panel pages recommend Quality mode (Image 2.0) and the Grok Imagine aspect ratio 2:3 (Poster) for portrait pages; do not leave it on Auto, which defaults to 3:2 landscape. If panel count or layout breaks, regenerate;
if the layout is right and only details are off, use image-edit.
