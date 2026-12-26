# grok-prompt-helper (v2.4.7)

Freeze-frame **Grok Imagine** prompt framework for standalone images, reference remixes & faithful remakes, 2–4 page mini-comics, major-beats chapter adaptations, and surgical post-render fixes.

## Quick Start (Grok.com)
1. Point Grok at the runtime kernel `SKILL.md`:
   `https://raw.githubusercontent.com/sdepo/grok-prompt-helper/main/SKILL.md`
2. Pitch a visual idea, paste a story passage, or attach a reference image.
3. On Turn 1, `SKILL.md` eagerly loads the matching mode file (`modes/manga-comic.md` or `modes/single-image.md`), prints a proof-of-load line, and delivers a **copy-paste prompt fence** (prompt-only by default—never auto-renders unless asked).
4. Use `re-anchor` in long chats to reload the kernel + active mode.

**v2.4.3 hardening:** Mode M delivers only the current turn's single page fence (never more than 1 full manga page per turn, even if all pages are requested); every field label starts on its own line (no single-line collapsed panels); re-anchors and mid-chat mode switches require a fresh URL fetch before printing `Loaded:`; `Clothes:` names every garment visible in the crop; `"empty"` transfer surfaces are judged per panel; object-only, inset, exterior, and hand-only panels omit non-visible character fields instead of writing `none`/`not visible`. The linter adds `SINGLE_LINE_COMPRESSED_FENCE` and flags bare `none`/`n/a` placeholders on character fields.

**v2.4.4 Camera Sightline & Facing Contract:** `Camera:` sets the single physical sightline, and every other field describes only what that lens can see. On non-frontal shots, `Pose:` separates torso facing from head facing and needs an explicit head-turn/profile cue before any expression (singular eye wording on profiles); multi-character shots lock each figure's lens-relative facing and foreground/midground depth. Step 0 keeps the full canonical `Character:` lock, and each panel copies only its angle-visible verbatim phrases (drop eye color and facial marks on strict rear or back-of-head shots). The linter adds advisory `CAMERA_SIGHTLINE_MISMATCH` and `NON_FRONTAL_MISSING_FACING_ANCHOR` warnings, and `CHARACTER_DRIFT_MUTATION` allows rear-view visibility selection.

**v2.4.5 Target-Region & Screen-Space Polish:** Rule 4 now asks for a viewpoint that naturally exposes the focal detail, splitting incompatible opposite-surface views (e.g., full front face + rear marks) into separate shots or using a natural side/3/4 profile. For ambiguous or non-frontal poses, subjects and key props are anchored in screen space (frame-left/frame-right, foreground/midground) with anatomically natural torso/head alignment described in positive cues only—never negative phrasing like `"without facing the lens"`. The linter adds the advisory `NEGATIVE_FACING_CUE` warning for `without/not/never/avoid facing` in `Pose:`.

**v2.4.6 Step 0 Trim:** Step 0 is now **Canon Cast & Proportion Locks**. It keeps the canon lookup (name, canon age, timeline/version), verbatim `Character:` locks, the concrete 18+ age anchor with mature and petite adult cues, wardrobe and transfer locks, relative height locks, and the OC/offline fallback. Ambiguous or younger canon characters default to a clearly aged-up 18+ adult version with mature adult facial structure and proportions. The duplicated moderation bullets are removed, and mode, module, template, and surgical-edit wording now refers to Step 0 cast and 18+ age locks. Visual inventory still logs factual clothing/coverage state as seen.

**v2.4.7 Curated Canon Catalog:** Step 0 now checks the curated on-demand canon female catalog on `main` first (`catalog/INDEX.md`, then `catalog/<slug>.md`; 259 series / 714 characters, hand-adjudicated) for a named canon female character or series, and falls back to live web search for male characters, unlisted series, new releases, or canon age/height confirmation.

## Four Core Use Cases
1. **Mini-Comic / Multi-Page Manga (`modes/manga-comic.md`):** 6 plain-language page archetypes (`M1-DOM-TOP` through `M6-SPLASH-INSET`), composable modifiers, shared page-level `Style:`/`Scene:`/`Atmosphere:`, and panel-scoped overrides.
2. **Standalone Image, Remix & Faithful Remake (`modes/single-image.md` + opt-in `modules/visual-inventory.md`):** framing codes (`S1-HERO` through `S4-DETAIL-ECU`), `PRESERVE`/`CHANGE` remix locks, and the Grid-First 2-Stage Hard Inspection Gate for faithful remakes.
3. **Major-Beats Distillation (`modes/manga-comic.md` §2):** distill a chapter or longer story into 4–6 turning points with `Kept:`/`Skipped:` outlines and numbered wardrobe locks across time skips.
4. **Surgical Post-Render Fixes (`SKILL.md`):** inspect the bad render first, diagnose (`Fix target | Locked`), then issue a 1–2 change Image-Edit fence (exempt from full 10-rule regeneration while keeping Step 0 cast and 18+ age locks intact) or a byte-identical Prompt Regen pass.

## Repository Layout
```text
SKILL.md                                 Runtime kernel (~120 lines, always loaded)
modes/
  manga-comic.md                         Mode M: mini-comics, manga layouts, major beats
  single-image.md                        Mode S: standalone images & S3-REMIX-LOCK
modules/
  visual-inventory.md                    Opt-in: faithful remake inspection & inventory
  intimate-wardrobe-and-reactions.md     Opt-in: blush/tears, undergarments, restraints
examples/
  EXAMPLE-page-01-spec-and-prompt.md     4-panel M2-DOM-BOT example + surgical fix
  EXAMPLE-action-diagonal-page.md        6-panel M4-DIAGONAL action example
project/
  visual-bible.md                        Starter template: cast & style locks
  continuity-locks.md                    Starter template: clothing/prop state per panel
  panel-specs/TEMPLATE-page-01.md        Starter template: page panel spec
  prompts/TEMPLATE-page-01-prompt.md     Starter template: multi-panel prompt assembly
reference/
  visual-director-template-pack.md       Planning templates on demand
archive/
  framework-reference-v2.2.md          Archived v2.2 deep reference (history only; not routed)
catalog/
  INDEX.md                               Curated canon female catalog index (series -> slug)
  <slug>.md                              Curated Step 0 locks per series
tools/
  lint_fence.py                          Mechanical prompt-fence linter (stdlib Python)
  test_lint_fence.py                     Unit & doc tests
```

## Key v2.4.6 Grammar Guarantees
- **Shared page headers:** declare `Style:`, `Scene:`, and `Atmosphere:` once at the top of a multi-panel page; add a panel `Scene:` override immediately after `Camera:` only when the setting changes, and a panel `Atmosphere:` override at the end only when lighting or kinetic effects change.
- **Concrete counts & zero visual hedging:** use concrete headcounts or tight ranges (`~10–12 seated adult women`, `2 men in dark suits`) instead of bare `multiple`/`many`/`several`, and commit to one visual choice inside the fence (no `"A or B"` hedging outside quoted dialogue).
- **Unified Visibility Filter:** `Camera:` crop governs `Clothes:`, `Hands:`, and `Expression:` together; omit unseen lines completely—never write standalone `not visible`, `none visible`, `hidden`, or `obscured` placeholders inside the fence.
- **Step 0 name + age & 18+ age anchors:** Step 0 lookup checks canon name, canon age, and timeline/version; `Character:` puts a concrete 18+ age or adult bracket next to the name (`Rina, 25-year-old woman`, `18+ woman`, `woman in her mid-20s`) instead of bare `adult`. Ambiguous or younger canon characters default to a clearly aged-up 18+ adult version with mature adult facial structure and proportions.
- **Grok Imagine Delivery:** Quality mode (Image 2.0), `2:3 (Poster)` for portrait pages (never `Auto`); for horizontal two-page spreads, `3:2 (Photo Print)` or `4:3 (Presentation)` (or split into two `2:3` pages).

## Local Validation
```bash
python3 tools/lint_fence.py examples/EXAMPLE-page-01-spec-and-prompt.md examples/EXAMPLE-action-diagonal-page.md modes/single-image.md
python3 -m unittest tools/test_lint_fence.py
```
