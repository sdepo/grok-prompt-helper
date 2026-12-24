# Mode M — Manga, Mini-Comic & Major-Beats

Load with core `SKILL.md`. Core grammar, 4-line evidence header, Step 0 locks, Rules 1–10, prompt-only default, and Surgical Fixes always apply.
Proof-of-load codes (`Loaded: modes/manga-comic.md | Code:`): `M1-DOM-TOP` · `M2-DOM-BOT` · `M3-TALL-SIDE` · `M4-DIAGONAL` · `M5-KINETIC` · `M6-SPLASH-INSET`.

## 1. Output Flow
1. Core router picks mode M → fetch this file → print proof-of-load.
2. Short pitch (2–3 sentences) or long story → write the beat outline (Section 2) above the fence; proceed without waiting for approval.
3. Allocate pages (Section 5) → choose an archetype + modifiers per page (Section 3) → pick shots (Section 4) → assemble only the current turn's single page fence.
4. Delivery per turn follows the core `SKILL.md` **Batch Delivery & Output Gate**: keep the outline above the fence, then deliver **1 full manga page per turn** when more than 1 page is requested (or more than 2 standalone highlight frames in mode S grammar), ending with `Delivered: Page 1 of N | Next: Page 2`. Later `next` turns deliver the next single page the same way.

## 2. Short-Pitch Treatment & Major-Beats Distillation
**Short pitch:** output a 4–6 line outline above the first fence:
```text
Intent anchor: focal moment = <one image the story turns on> | mood = <tone> | non-negotiables = <user must-haves>
Beats: 1 <beat> · 2 <beat> · 3 <beat> · ... (each = one frozen instant)
Pages: <N> pages, <panels per page> | Layouts: P1 <code> → P2 <code> → ...
```
List filled-in details as `[Assumed — confirm]` below the fence. Do not block for approval unless a Stop-and-Ask trigger fires.

**Major beats (longer story / chapter distillation):**
- **Beat budget:** distill a chapter or multi-scene story to **4–6 visual turning points** (setup, escalation, turn, climax, aftermath). Route to **2–3 tight comic pages** when beat-to-beat sequence matters, or **4–6 standalone highlight frames** (mode S grammar per frame) when each beat stands alone.
- **Continuity across time skips & outfit changes:** lock each recurring character's verbatim Step 0 `Character:` anchor once outside the fence, and tag wardrobe states (`Outfit A`, `Outfit B`). Repeat the full verbatim `Character:` + active `Clothes:` string in every page or highlight frame (never `"same outfit as Beat 1"`). Show time skips through visible static cues (lighting, setting, clothing, prop state), never prose like `"later that night"` in `Scene:`.
- **Outline above the first fence:**
```text
Kept: 1 <setup> · 2 <escalation> · 3 <turn> · 4 <climax> · 5 <aftermath>
Skipped: <travel / exposition / minor dialogue cut>
Locks: Mara [Outfit A: yellow rain jacket, black cargo pants (B1–B2) | Outfit B: gray wool sweater, black cargo pants (B3–B5)]
Format: 2 tight pages (P1 M1-DOM-TOP, P2 M2-DOM-BOT)  # or: 5 standalone highlight frames (mode S)
```

## 3. Manga Page Layouts: 6 Archetypes + Modifiers
**Panel count (canonical):** 3–4 panels per page is only the default when no count is given. Always honor a requested count
(5, 6, 7+ panels, tiny insets); group dense pages into tiers (`M5-KINETIC`) instead of refusing or squeezing into a grid.

**Archetypes (portrait page, left-to-right unless stated; plain visual language, no forced `% W × % H`):**
- `M1-DOM-TOP` — Dominant Top: large full-width hero/establishing panel across the top + smaller supporting beats below.
- `M2-DOM-BOT` — Dominant Bottom: smaller setup panels on top + large full-width payoff/reaction panel at the bottom.
- `M3-TALL-SIDE` — Tall Side / Vertical Cascade: full-height vertical strip on one side + stacked panels on the other
  (falls, looming scale, full-body stance). Right-to-left reading mirrors the tall strip to the right.
- `M4-DIAGONAL` — Diagonal Action / Clash: 1–2 slanted internal dividers creating dynamic wedges for combat, pursuit, or speed.
- `M5-KINETIC` — Kinetic Breakdown (5–7 panels): establisher → rapid micro-beats (trigger → flash → impact) → reaction,
  grouped into tiers, optionally with 1–2 tiny insets.
- `M6-SPLASH-INSET` — Splash + Insets: near full-bleed anchor illustration with 1–2 crisp overlapping detail boxes.
- Quiet/dialogue pacing: uneven horizontal tiers with wider white gutters slow the read; keep borders straight.

**Composable modifiers (1–2 max per page; 1 max on 6–7 panel pages):**
- `slanted-cut` — angled internal white divider between two beats.
- `full-bleed` — climactic panel drops outer borders to the page edge.
- `border-break` — weapon, limb, hair, or impact burst crosses the black frame line into the white gutter.
- `overlapping-inset` — tiny sharp-bordered detail box overlapping a corner of a larger panel.
- `gutter-timing` — hairline white gutters for rapid speed; wide white band for a beat or pause.

**Size contrast + shot variety:** make the decisive beat the largest panel; change shot scale or angle between adjacent panels;
cap dramatic rule-breaks at 1–2 per page; avoid four equal boxes unless requested. Vary archetypes across consecutive pages
(e.g., `M1-DOM-TOP` → `M3-TALL-SIDE` or `M4-DIAGONAL` → `M2-DOM-BOT`). Use an inset only when it answers a question the main panel raises.

**Plain visual layout grammar (inside the fence):**
1. Page header: shared `Style:` → shared `Scene:` → shared `Atmosphere:` (when panels share location/lighting).
2. Layout line, stated once: total panel count (say whether insets are included), reading direction (`left-to-right` or `right-to-left`),
   white-gutter firewall (`clean white gutters, thick black borders, no blending between panels`), then tiers in reading order.
   Every single-panel tier states `full-width` (e.g., `middle tier: one full-width medium panel`) to prevent L-shaped gutter merges.
   Example: `Portrait page, 6 panels including 1 tiny overlapping inset | Reading order: left-to-right | clean white gutters, thick black borders, no blending between panels | ...`
3. Each panel opens with a plain tier/zone cue ending in a colon (`Top tier, wide panel:`, `Middle tier, slanted left:`, `Tiny overlapping lower-right inset:`). Never write `PANEL 1` or `INSERT`.
4. Inside each panel (aligns with core `SKILL.md`): `Camera:` → optional `Scene:` override (only when location/visible set changes) → character blocks (`Character:` `Clothes:` `Hands:` `Expression:` → speaker's `Dialogue:` if spoken → `Pose:`) → optional `Atmosphere:` override (only when lighting changes or adding panel-scoped kinetic effects like `Atmosphere: black-and-white radial speed lines converging on the impact point`).
   Every field label (`Camera:`, `Scene:`, `Character:`, `Clothes:`, `Hands:`, `Expression:`, `Dialogue:`, `Pose:`, `Atmosphere:`) inside a panel starts on its own new line—never collapse a panel's fields onto one paragraph line.
5. **Visibility-driven fields:** include `Character:`/`Clothes:`/`Hands:`/`Expression:`/`Pose:` only for what is actually visible in that panel. Object-only, exterior, inset, or hand-only panels omit every non-visible field completely—never write `none`, `n/a`, or `not visible` (a hand-only ECU omits `Expression:`).

**Micro-panel & inset discipline:** restrict tiny insets and narrow strips to one high-contrast focal object (eye, trigger finger, muzzle flash, clenched fist) with minimal or no background.

## 4. Shot-Progression Menu by Story Function (aligns with core Camera Selector)
- **Power / threat / scale:** moderate low angle or low wide shot (extreme worm's-eye only if requested).
- **Reaction / intimidation:** over-the-shoulder (dark simple foreground shoulder; key face visible) or tight two-shot.
- **Key object / restraint / contact:** extreme close-up (ECU) or side-profile detail.
- **Vulnerability / isolation:** moderate high angle looking down (extreme top-down only if requested).
- **Release / aftermath / transition:** wide environmental or exterior pull-back.
Choose by story function (eye-level 3/4 default over flat front-facing); avoid accidental adjacent repeats; max 1 medium front-facing panel on 4-panel pages (Rule 3).

## 5. Beat-Driven Multi-Page Pacing
- Default 3–4 beats per page (one beat may take 1–2 panels: action + reaction/detail); action breakdowns may use 5–7 panels (`M5-KINETIC`).
- Honor a requested page/panel count in the plan/outline across turns; otherwise allocate from total beats (typically 2–3 pages of 3–4 panels for a mini-comic; 1 page for a 3–4 beat gag).
- **Never deliver more than 1 full manga page per turn**, even if the user asks for all pages at once; outline the rest and end with `Delivered: Page X of N | Next: Page X+1`.
- Give the climax the dominant panel (often bottom or full-bleed on the final page) and end pages on a forward-pulling beat.

## 6. Continuity Across Pages
- Keep Step 0 `Character:` and wardrobe locks verbatim on every page (never paraphrase); track clothing state per panel in continuity locks.
- Lock set geometry once in the page-level `Scene:` (override in a panel only when its setting changes; Rule 8).
- Optional shared `Cast:` header pairs with verbatim panel `Character:`/`Clothes:` locks.
- Restraint/contact beats, `"empty"` transfer surfaces (per panel, only where the surface is actually bare in that panel), and crop-governed `Clothes:`/`Hands:`/`Expression:` follow core Step 0 and Rules 4 & 7.

## 7. Examples
- `examples/EXAMPLE-page-01-spec-and-prompt.md` — 4-panel asymmetric dominant-bottom page with evidence header:
  `https://raw.githubusercontent.com/sdepo/grok-prompt-helper/main/examples/EXAMPLE-page-01-spec-and-prompt.md`
- `examples/EXAMPLE-action-diagonal-page.md` — 6-panel diagonal + inset action page with shared `Style:`/`Scene:`/`Atmosphere:`:
  `https://raw.githubusercontent.com/sdepo/grok-prompt-helper/main/examples/EXAMPLE-action-diagonal-page.md`
