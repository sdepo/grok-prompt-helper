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
| 2026-12-22 | v2.1 → v2.2-candidate | `SKILL.md` grew to 33 KB; activation fetched `README.md` too; stale crop-only wording contradicted the visibility filter | Rule bloat and contradictions dilute the rules that matter | Slim runtime `SKILL.md`; old full text moved to `reference/framework-reference.md`; `README.md` dropped from activation; contradictions reconciled | Audit of `750d684` | hypothesis (pending A/B) |
| 2026-12-22 | v2.1 → v2.2-candidate | The same model that writes a fence also grades it | Mechanical checks should not depend on self-grading | Added `tools/lint_fence.py` + `tools/test_lint_fence.py` | Unit tests on deliberately broken fixtures | hypothesis (pending A/B) |

**A/B proof test (planned, not yet run):**
- **Arm A:** `main` at `750d684` (v2.1). **Arm B:** branch `v2.2-slim-candidate`.
- **Manuscript:** [`tests/ab-bait-manuscript.md`](tests/ab-bait-manuscript.md), frozen, 5 pages, SFW, built to bait the known failure modes.
- **Runs:** 3 fresh chats per arm, no coaching after the manuscript is given.
- **Scoring:** run `python3 tools/lint_fence.py` on each delivered page; compare Pages 1–2 against Pages 3–5 to see whether rules decay later in the chat; also check by eye for active-beat mid-state fidelity and Step 0 proportion locks, which the linter cannot judge.
- Ship v2.2 only if Arm B beats Arm A on those numbers. Record results here as new rows.

