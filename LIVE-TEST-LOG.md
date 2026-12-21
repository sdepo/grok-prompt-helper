# Live Test Log

**Framework Version:** v2.0.4

Lightweight empirical log of live Grok Imagine test runs. Findings are batched here before cutting minor releases (`v2.1`, etc.), while [Issue #1](https://github.com/sdepo/grok-prompt-helper/issues/1) stays focused on review discussions.

- Log **one symptom per row**.
- Prefer **testing one change at a time**, so it is clear which change moved the result.
- **Batch 3–5 runs** before cutting `v2.1`.

**Status values:** `observed` (seen in a run, not yet retested) · `A/B-confirmed` (compared against the previous version in live tests) · `adopted` (written into the framework).

| Date (UTC+10) | Version | Symptom | Hypothesis | Rule Changed | Evidence / Scope | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-21 | v2.0.1 → v2.0.2 | Lower-body / leg crops cut off; bound wrists missing visible hands; vague pose/expression shorthand; multi-panel crowding & room shortcuts | Moving Camera before Scene sets framing early; explicit hand/finger visibility + crop-boundary pose geometry + pacing gate prevent drift | Moved Camera before Scene; required visible hands/fingers for cuffed wrists; banned vague pose/expression shorthand; added pacing gate, shot variety, no-compression & spatial layout rules | Live Grok.com Expert blind tests (user-confirmed) | adopted |
| 2026-12-21 | v2.0.3 | Duplicate Camera line in SKILL.md §4; tension between No-Compression and crop-limited omission; situational title covering; cross-page continuity gap | Clean template contradictions and anchor spatial layout to world space | Deleted duplicate Camera line; separated full storage (continuity-locks) from crop-only prompt omission; marked title covering situational; added Page N → Page N+1 check | Round 3 reviews (ChatGPT, Gemini, Claude) + user confirmation | adopted |
| 2026-12-21 | v2.0.4 | Named existing characters generated with generic identical body sizes when story prompt omitted measurements | Agent lacked a mandatory pre-Page-1 cast/proportion gate and canon lookup step | Added Step 0 Canon Cast & Proportion Check (search when available, visual-only standalone anchors, pairwise Relative Height Locks, `[Assumed — confirm]` fallback, Pre-Gen QC gate) | Live Grok.com Expert multi-panel story test + 3-AI critique + live canon-lookup verification | adopted (pending live A/B confirmation) |
