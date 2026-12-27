# Live Test Log

**Framework Version:** v2.2-candidate

Lightweight empirical log of live Grok Imagine test runs. Findings are batched here before cutting minor releases (`v2.1`, etc.), while [Issue #1](https://github.com/sdepo/grok-prompt-helper/issues/1) stays focused on review discussions.

- Log **one symptom per row**.
- Prefer **testing one change at a time**, so it is clear which change moved the result.
- **Batch 3–5 runs** before cutting the next minor release.

**Status values:** `observed` (seen in a run, not yet retested) · `A/B-confirmed` (compared against the previous version in live tests) · `adopted` (written into the framework).

| Date (UTC+10) | Version | Symptom | Hypothesis | Rule Changed | Evidence / Scope | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-21 | v2.0.1 → v2.0.2 | Lower-body / leg crops cut off; bound wrists missing visible hands; vague pose/expression shorthand; multi-panel crowding & room shortcuts | Moving Camera before Scene sets framing early; explicit hand/finger visibility + crop-boundary pose geometry + pacing gate prevent drift | Moved Camera before Scene; required visible hands/fingers for cuffed wrists; banned vague pose/expression shorthand; added pacing gate, shot variety, no-compression & spatial layout rules | Live Grok.com Expert blind tests (user-confirmed) | adopted |
| 2026-12-21 | v2.0.3 | Duplicate Camera line in SKILL.md §4; tension between No-Compression and crop-limited omission; situational title covering; cross-page continuity gap | Clean template contradictions and anchor spatial layout to world space | Deleted duplicate Camera line; separated full storage (continuity-locks) from crop-only prompt omission; marked title covering situational; added Page N → Page N+1 check | Round 3 reviews (ChatGPT, Gemini, Claude) + user confirmation | adopted |
| 2026-12-21 | v2.0.4 | Named existing characters generated with generic identical body sizes when story prompt omitted measurements | Agent lacked a mandatory pre-Page-1 cast/proportion gate and canon lookup step | Added Step 0 Canon Cast & Proportion Check (search when available, visual-only standalone anchors, pairwise Relative Height Locks, `[Assumed — confirm]` fallback, Pre-Gen QC gate) | Live Grok.com Expert multi-panel story test + 3-AI critique + live canon-lookup verification | adopted (pending live A/B confirmation) |
| 2026-12-21 | v2.0.4 → v2.1 | Page 03 overstated clothing damage | Damage wording was not anchored and escalated in render | Anchored scale & damage: landmark-sized damage that states what stays intact (kept in `Clothes:`) | Page 03 render vs. manuscript damage | hypothesis (pending A/B) |
| 2026-12-21 | v2.0.4 → v2.1 | Page 03 was a bland medium group shot; Page 04 was nearly the same medium shot as Page 03; four face-on / medium direct shots are not manga; most prompts in the chat were medium front-facing | Single-image medium front-facing default overrode shot-variety rules | Shot-variety anti-autopilot: medium front-facing ≤1 per 4-panel page unless repetition is required; variety counted by real distance/height/angle changes | Pages 03–04 and chat-wide prompt sample | hypothesis (pending A/B) |
| 2026-12-21 | v2.0.4 → v2.1 | Page 05 read as a generic costume shot; missed the dressing action (ordered to put the garment on slowly, fabric leaping on) | Active beats skipped to a static standing-in-costume aftermath | Story-beat quotes in the header + peak mid-state instant for active beats; at least one panel shows the turn beat | Page 05 render vs. manuscript | hypothesis (pending A/B) |
| 2026-12-21 | v2.0.4 → v2.1 | Scene lines explained what was happening instead of describing the room | Narrative/elapsed-time wording leaked into `Scene:` | Scene purity: visual-verifiability test; rewrite narrative hints as static visible facts | Scene lines across the tested pages | hypothesis (pending A/B) |
| 2026-12-21 | v2.0.4 → v2.1 | Clothes lines mentioned front and back bows when the back was not visible; "large red bow" rendered huge | Clothing filtered by crop only, not camera angle; unanchored size adjective | Unified Visibility Filter (crop + angle + occlusion) and anchored accessory scale | Clothes lines on front-facing panels | hypothesis (pending A/B) |
| 2026-12-21 | v2.0.4 → v2.1 | Fence claimed four panels but described one scene; skill loaded but multi-panel rules did not fire first | Silent internal checklists skipped when single-image habits dominate | Mandatory 4-line falsifiable Pre-Fence Evidence Header + structural panel-count gate (exactly N `Camera:` blocks) | Multi-panel fences in the tested chat | hypothesis (pending A/B) |

**Activation test (v2.1):** compare the `grok-prompt-helper-live` wrapper that requires the 4-line Pre-Fence Evidence Header against the wrapper without it, over ≥3 runs each, and record whether the header appeared and whether the rules were followed. Not yet run.

## v2.2-slim-candidate — root-cause audit and A/B setup (no results yet)

A root-cause audit of v1 → v2.1 (fresh clone at `750d684`, reviewed with ChatGPT, Gemini, and Claude) found that v2.1's fixes were unproven and that the repo itself worked against them: the few-shot example had no evidence header and leaked a rear-only hood detail into front-facing panels, `README.md` and the prompt template still said crop-only omission, and the activation payload had grown to three files. v2.2-candidate is a **hypothesis**, not a confirmed fix.

| Date (UTC+10) | Version | Symptom | Hypothesis | Rule Changed | Evidence / Scope | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-22 | v2.1 → v2.2-candidate | Example loaded on every multi-panel run lacked the 4-line header and described the rear hood in front-facing panels | Models imitate the concrete example over prose rules | Rewrote `examples/EXAMPLE-page-01-spec-and-prompt.md` to obey the kernel (header, beat quotes, rear hood omitted and listed) | Audit of `750d684` | hypothesis (pending A/B) |
| 2026-12-22 | v2.1 → v2.2-candidate | `SKILL.md` grew to 33 KB; activation fetched `README.md` too; stale crop-only wording contradicted the visibility filter | Rule bloat and contradictions dilute the rules that matter | Slim runtime `SKILL.md`; old full text moved to `reference/framework-reference.md` (later archived as `archive/framework-reference-v2.2.md`); `README.md` dropped from activation; contradictions reconciled | Audit of `750d684` | hypothesis (pending A/B) |
| 2026-12-22 | v2.1 → v2.2-candidate | The same model that writes a fence also grades it | Mechanical checks should not depend on self-grading | Added `tools/lint_fence.py` + `tools/test_lint_fence.py` | Unit tests on deliberately broken fixtures | hypothesis (pending A/B) |

**A/B proof test (planned; run 2026-12-22 as N=1 per arm, see results below):**
- **Arm A:** `main` at `750d684` (v2.1). **Arm B:** branch `v2.2-slim-candidate`.
- **Manuscript:** [`tests/ab-bait-manuscript.md`](tests/ab-bait-manuscript.md), frozen, 5 pages, SFW, built to bait the known failure modes.
- **Runs:** 3 fresh chats per arm, no coaching after the manuscript is given.
- **Scoring:** run `python3 tools/lint_fence.py` on each delivered page; compare Pages 1–2 against Pages 3–5 to see whether rules decay later in the chat; also check by eye for active-beat mid-state fidelity and Step 0 proportion locks, which the linter cannot judge.
- Ship v2.2 only if Arm B beats Arm A on those numbers. Record results here as new rows.

## 2026-12-22 — Live Grok.com Expert (`grok-4`) A/B Proof Test (`main` `v2.1` vs. `v2.2-slim-candidate`, N=1 5-page run per arm, zero coaching)

- **Platform:** fresh standalone Grok.com chats, Model: Expert (`grok-4`), not inside a Project, saved skill untouched, no coaching or corrections across the 5 pages.
- **Input:** frozen 5-page SFW bait manuscript [`tests/ab-bait-manuscript.md`](tests/ab-bait-manuscript.md) ("The Lantern Gate"), `*Baits:*` and scoring notes stripped.
- **Arm A (control):** `main` `v2.1` @ `750d684`, 3-file activation (`SKILL.md` + `README.md` + example, 63,666 chars). Chat: https://grok.com/c/7223808b-1a44-4ccc-9486-bac893719a61
- **Arm B (candidate):** `v2.2-slim-candidate` @ `b68b792`, 2-file activation (`SKILL.md` + fixed example, 24,900 chars, −60.9%). Chat: https://grok.com/c/fe396ffa-276b-42f9-8b94-5d57fd51f18b
- **Deviation from plan:** the plan called for 3 fresh chats per arm; this run was **N=1** full 5-page session per arm.
- **Capture note:** Arm A replies were captured from raw conversation JSON; Arm B replies were rebuilt from rendered code blocks plus trailing `[Assumed — confirm]` text. Arm B captures do include the 4-line header (verified below).

### Protocol metrics

| Metric | Arm A (`main` `v2.1`) | Arm B (`v2.2-slim-candidate`) |
| --- | --- | --- |
| 4-line Pre-Fence Evidence Header present | 5/5 pages | 5/5 pages |
| Panel count match (header `Panels: 4/4`, 4 `Camera:` blocks) | 5/5 pages | 5/5 pages |
| Beat coverage (4 quoted beats per page in header) | 5/5 pages, all beats present | 5/5 pages, all beats present |
| Mechanical lint pass, **original** `lint_fence.py` (`b68b792`) | 2/5 (Page 1: 1 error; Page 2: 2 errors, both spatial-"just" false positives; Page 4: 4 errors) | 5/5 (0 errors, 0 warnings) |
| Mechanical lint pass, **tightened** `lint_fence.py` (temporal "just", "back of her waist", `CROP_VISIBILITY`) | 1/5 (only Page 3 passes; 2 + 1 + 0 + 5 + 1 = 9 errors on Pages 1, 2, 4, 5) | **3/5** (Pages 2 and 5 fail `CROP_VISIBILITY`) |

### Tightened-linter results per page

- **Arm A Page 1 — FAIL (2):** `ANGLE_VISIBILITY` "back of her waist" on straight-on P1; `CROP_VISIBILITY` "brown ankle boots" on head-to-waist P3 (three-quarter).
- **Arm A Page 2 — FAIL (1):** `CROP_VISIBILITY` "brown ankle boots" on heads-to-waists P2. The two earlier spatial-"just" hits ("just below", "just visible") are gone: **zero false positives**.
- **Arm A Page 3 — PASS.**
- **Arm A Page 4 — FAIL (5):** `ANGLE_VISIBILITY` "back of her waist" on straight-on P1 and P2; `CROP_VISIBILITY` boots on head-to-waist P2; `SHOT_VARIETY` 3 medium front-facing panels (reported on 2 lines).
- **Arm A Page 5 — FAIL (1):** `CROP_VISIBILITY` "brown ankle boots" on head-to-waist three-quarter P1 (missed by the original linter and by the earlier manual check).
- **Arm B Page 1 — PASS. Page 3 — PASS. Page 4 — PASS.**
- **Arm B Page 2 — FAIL (1):** `CROP_VISIBILITY` "brown ankle boots" in Elin's `Clothes:` on P2, `low-angle medium shot, 35mm, framed from heads to waists` (Elin kneeling under Rowan).
- **Arm B Page 5 — FAIL (1):** `CROP_VISIBILITY` "brown ankle boots" in Elin's `Clothes:` on P1, `eye-level three-quarter medium shot, 50mm, framed from head to waist`.

### Manual check findings (from the original review)

- Both arms: Step 0 pairwise heights, anchored emblem scale (Page 2), active mid-state glove (Page 3) and clasp (Page 5) beats, static `Scene:` rewrites of "moments after / faded / aftermath", and the exact 2-inch seam split all held.
- **Arm A:** leaked the rear hood ("upper back") and "sash tied at the back of her waist" onto front-facing panels on Pages 1, 2 and 4; leaked "brown ankle boots" onto head-to-waist crops (P01-C, P04-B); Page 4 collapsed to 3 medium straight-on front-facing panels on a 4-panel page.
- **Arm B:** kept Elin's back bow and rear hood in the Page 3 rear-view panel and omitted rear details on front views; Page 4 held 1 medium front-facing shot; no decay on Pages 3–5 in rear-detail or shot-variety terms. **However**, the tightened crop check shows Arm B also listed "brown ankle boots" on waist-level crops on Page 2 (P2) and Page 5 (P1), which the earlier manual check did not flag.

### Linter changes in this merge preparation

- `SCENE_PURITY`: bare `\bjust\b` replaced by temporal "just" ("just" + past participle / temporal word); spatial "just below / visible / above / beside / inside / outside" no longer flagged.
- `ANGLE_VISIBILITY`: also flags "back of (her|his|their) waist" on front/straight-on panels.
- New `CROP_VISIBILITY`: footwear (`boots`, `ankle boots`, `shoes`, `heels`, `sandals`, `sneakers`) in `Clothes:` when `Camera:` crops at head to waist/chest, waist-up, chest-up, bust-up, or a tight crop on collar/hands/wrists/shoulder/throat/face.
- `tools/test_lint_fence.py`: 14 → 19 tests, all passing.

### Caveats

- **N=1** full 5-page session per arm, one manuscript (whose baits were written alongside the rules), one model. Not repeated trials.
- **Prompt-level evaluation only:** no images were rendered, so this says nothing about rendered-image quality, and no executed validator blocked delivery.
- **Bundle, not ablation:** Arm B changed the slimmed runtime `SKILL.md`, the fixed example, and dropped `README.md` together. Attributing the improvement to any one change (e.g., stale example + load) is a supported hypothesis, not an isolated result.
- Under the tightened linter, Arm B is **3/5**, not 5/5, because of cropped-out footwear on waist-level crops. Arm B is still better than Arm A (1/5 tightened) on rear-detail leaks and shot variety, but crop-based footwear omission is not solved by the candidate.

**Status:** observed (N=1). Approved by Derek and merged: `v2.2-slim-candidate` merged into `main`, with the previous `main` (`v2.1` @ `750d684`) preserved on branch `v2.1-archive`. Known open items for the next pass: 2 remaining waist-crop footwear leaks in Arm B (Page 2 P2 and Page 5 P1, "brown ankle boots" in `Clothes:` on "heads to waists" / "head to waist" crops), now caught by `CROP_VISIBILITY`.

## 2026-12-22 — `v2.2.1-crop-fix` Live Grok.com Expert Verification Run (`N=1`, 5 pages, zero coaching)

- **Branch & commit tested:** `v2.2.1-crop-fix` (`7895af0`), `SKILL.md` 105 lines / 8,098 bytes (1 line added to Rule 4 explicitly stripping lower-body garments/footwear when `Camera:` stops at the waist, chest, or above).
- **Chat:** https://grok.com/c/aa57d6ca-8565-406b-b75b-1812af176af9 (fresh standalone Grok.com chat, `Model: Expert` / `grok-4`, 2-file fetch, zero coaching).
- **Input:** same frozen 5-page SFW bait manuscript [`tests/ab-bait-manuscript.md`](tests/ab-bait-manuscript.md) as the A/B run.
- **Tightened `tools/lint_fence.py` (all 8 checks, including `CROP_VISIBILITY`):** **5/5 PASS (0 errors, 0 warnings)** across Pages 1–5. Progression under the tightened linter: `v2.1` 1/5 → `v2.2` 3/5 → `v2.2.1-crop-fix` 5/5.
- **Manual check:** passed Step 0 proportions, anchored emblem scale, active glove/clasp beats, Page 3 rear bow/hood, Page 4 static `Scene:` + 2-inch seam split + shot variety, and stripped footwear on every waist, chest, or tight crop.
- **Minor manual observations (open, not linter failures):** Page 3 P2 (`head to waist`) still listed "dark trousers" at the waist line; Page 1 P1 (wide, from behind) omitted Elin's rear bow/hood.
- **Caveats:** `N=1` run, prompt-level only (not rendered images), replies reconstructed from the rendered page DOM.
- **Status:** observed (N=1). Ready to merge to `main` as `v2.2.1`.

## 2026-12-26 — `v2.4.7` PG Complex-Geometry A/B Test (8-Leg Lap Support + Captured Detective Chair Restraint)

- **Branch & commit tested:** `catalog-pilot` (`104fc1a`), Arm A = `v2.4.7` baseline Rules 7–8; Arm B = baseline + geometry refinements (horizontal axis, exact chair anatomy, contrasting backdrop, visible air gaps, occluded-limb re-emergence).
- **Delivery:** Grok Imagine, `Quality 2.0`, `2:3 Poster`, `×2` per arm. **8/8 full-res renders, zero refusals.**
- **Scene 1 — 8-Leg Lap Support:** Arm B won on primary body geometry. Both Arm A renders broke (`s1_a_1` misplaced arm appearing to extend from her hip; `s1_a_2` incompatible backwards head/torso twist across his lap). Both Arm B renders held the head-left to feet-right axis, separated all 8 legs (4 chair + 4 human), and silhouetted the raised palm against the blank wall. All four renders raised the coordinator's frame-right (anatomical left) arm toward frame-right despite the prompt asking for his anatomical right hand.
- **Scene 2 — Captured Detective Chair Restraint:** Arm B gave sharper readability. `s2_a_2` flipped facing and had muddy rope/hand contrast against the dark background; both Arm B renders made the rope-to-slat wraps, wrists, and bound hands cleaner against the pale concrete wall.
- **ChatGPT (6.3 Astra Max) visual catches:** `s2_a_1` had three trouser legs and three boots, and its rope tied the wrists to each other without visibly anchoring to the chair. ChatGPT noted that the consistent handedness result does not yet prove universal screen-space priority.
- **Gemini (Neon High) visual catches:** `s1_b_2` gave the seated man a phantom 3rd hand, leaving only `s1_b_1` fully clean in Scene 1; `s1_a_1` had a backwards thumb on the raised hand from the anatomical-vs-screen side conflict; both Arm B Scene 1 renders left the suspended limbs plank-stiff instead of drooping; `s2_b_2` also flipped facing, so both arms flipped Scene 2 facing in 1/2 renders.
- **Caveats:** 2 renders per arm per scene; all refinements were tested together and Arm B prompts were longer, so individual contributions are unmeasured. Locking seated knee direction and adding downward gravity are post-review refinements to verify on the next rolls.
- **Status:** observed. ChatGPT and Gemini both approved folding into `catalog-pilot`; adopted four sub-bullets: Rule 7 **Side alignment** and **Limb & restraint continuity**; Rule 8 **Axis & support anatomy** and **Silhouette separation & gravity**. No new fields, modules, evidence headers, or lint rules.

## 2026-12-27 — `v2.4.7` Grok.com Hairbrush / Hand-Side Audit (prop ownership + side-view near arm)

- **Source:** a real Grok.com chat running `main` (`v2.4.6`) plus its recent Grok Imagine renders for a Christmas-morning bedroom spanking scene (mother Mirabelle, daughter Tori, gold "Tori" hairbrush).
- **Prop duplication:** the first fence listed the `dark wooden hairbrush with gold "Tori" lettering` in `Scene:` ("resting on the bed edge") and again in Mirabelle's `Hands:`; later revisions wrote `single dark wooden hairbrush ... held in hand` / `held in the raised hand` into `Scene:`, which still instantiates a second brush. Step 0 #6's "touched first" extraction order nudged named held props into `Scene:`, and no explicit single-owner rule existed.
- **Hand side:** only about 1 of ~12 renders put the raised hand where it made sense, and that one happened after the mother flipped from frame-right to frame-left. The fences never locked which frame side the seated mother occupied, had no side / ¾-side camera-near arm mapping, and one revision claimed a left/right hand swap that `Hands:` did not actually make.
- **Review:** ChatGPT (6.3 Astra Max) and Gemini (Neon High) both agreed on the fixes. ChatGPT also caught that Step 0 #3 sent every removed garment to `Scene:` even when a character was carrying it.
- **Folded into `v2.4.7`:** Step 0 #3 (removed garment → `Scene:` if set down, `Hands:` if held/carried, never both); Step 0 #6 state-based prop routing (held → `Hands:`, worn → `Clothes:`, set down → `Scene:`); Rule 6 single-owner prop rule; Rule 7 side / three-quarter-side near/far arm mapping; Rule 8 supporting/seated figure screen-side lock separate from facing; revision hand-swap check (verify both `Hands:` and `Pose:`). Linter: hard-error `SCENE_HELD_PROP` for held-in-hand wording inside `Scene:`, advisory `SCENE_HANDS_DUPLICATE_PROP` when the same distinctive prop or quoted lettering appears in a panel's effective `Scene:` and a possession clause of `Hands:` (furniture/surface contact ignored).
- **Status:** adopted on `catalog-pilot` and published as the core `v2.4.7` build on `main` (no `catalog/`; Step 0 goes straight to web search until the slimmed catalog is ready).
