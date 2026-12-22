# Mode M — Manga, Mini-Comic & Major-Beats

Load with core `SKILL.md`. Core grammar, 4-line evidence header, Step 0 gate, Rules 1–10, and Surgical Fixes always apply.
Proof-of-load codes (print one after `Loaded: modes/manga-comic.md | Code:`): `L1-DOM-TOP` · `L2-DOM-BOT` · `L3-INSET-FOCUS` · `L4-TALL-SIDE`.

## 1. Output Flow
1. Core router picks mode M → fetch this file → print proof-of-load.
2. Short pitch (2–3 sentences) or long story → write the beat outline (Section 2) above the fences; proceed without waiting for approval.
3. Allocate pages (Section 5) → choose a layout per page (Section 3) → pick shots (Section 4) → assemble fences per core grammar.

## 2. Short-Pitch Treatment & Major-Beats Distillation
**Short pitch:** output a 4–6 line outline above the first fence:
```text
Intent anchor: focal moment = <one image the story turns on> | mood = <tone> | non-negotiables = <user must-haves>
Beats: 1 <beat> · 2 <beat> · 3 <beat> · ... (each = one frozen instant)
Pages: <N> pages, <panels per page> | Layouts: P1 <code> → P2 <code> → ...
```
List filled-in details as `[Assumed — confirm]` below the fences. Do not block for approval unless a Stop-and-Ask trigger fires.

**Major beats (longer story/chapter):** deliberately keep only key visual turning points (setup, escalation, turn, climax, aftermath).
In the outline, list `Kept: <beats>` and `Skipped: <beats>`, then route to **tight comic pages** (sequence matters) or
**standalone highlight frames** (each beat works alone; use single-image mode S grammar per frame).

## 3. Panel Layout Variety
**Hard preference:** avoid four equal `48% × 46%/50%` boxes unless explicitly requested. Give each page at least one dominant panel
(`96% W × 50–55% H`, or a tall vertical) plus 1–3 smaller reaction/detail panels. Vary the layout across consecutive pages.
Put the dominant panel on the page's focal beat. Panels stay below 100% so narrow white gutters remain.
On 2+ page sequences, don't repeat the same 3-panel silhouette back-to-back: avoid pairing `L1-DOM-TOP` and `L2-DOM-BOT` alone; mix in `L4-TALL-SIDE` or `L3-INSET-FOCUS`.

**Templates (portrait page, left-to-right reading unless stated):**
- `L1-DOM-TOP` — establishing/arrival opens the page:
  Top full-width (`96% W × 52% H`) + Bottom-left (`48% W × 44% H`) + Bottom-right (`48% W × 44% H`).
- `L2-DOM-BOT` — reactions build to a wide payoff (verified example layout):
  Top-left (`48% W × 46% H`) + Top-right (`48% W × 46% H`) + Bottom full-width (`96% W × 50% H`)
  + optional Bottom-right inset (`22% W × 20% H`, overlapping the bottom-right corner of the bottom panel).
- `L3-INSET-FOCUS` — one big action/impact beat with a detail and a reaction:
  Full-bleed dominant (`96% W × 68% H`) + detail inset (`26% W × 22% H`, overlapping a corner of the dominant panel clear of faces/key hands)
  + Bottom reaction strip (`96% W × 26% H`).
- `L4-TALL-SIDE` — full-body stance, fall, or vertical scale (right-to-left reading mirrors left/right, so the tall panel sits on the right):
  Left tall vertical (`42% W × 96% H`) + Right top (`54% W × 46% H`) + Right bottom (`54% W × 46% H`).

Suggested rotation for a 3-page mini-comic: `L1-DOM-TOP` → `L4-TALL-SIDE` or `L3-INSET-FOCUS` → `L2-DOM-BOT`.
Use an inset only when it answers a question the main panel raises (what is in the case, what the hand holds).

## 4. Shot-Progression Menu by Story Function (optional menu, not a fixed sequence)
- **Establish power gap / scale:** worm's-eye or low wide shot.
- **Reaction / intimidation:** over-the-shoulder or tight two-shot.
- **Key object / restraint / contact:** extreme close-up (ECU) or side-profile detail.
- **Dominance / vulnerability:** high-angle looking down.
- **Release / aftermath / transition:** wide or exterior pull-back.
Choose by what the beat does. Never repeat the same distance + height + angle on adjacent panels; on 4-panel pages,
at most 1 medium front-facing / straight-on panel (core Rule 3).

## 5. Beat-Driven Multi-Page Pacing
- Cap at 3–4 beats per page (one beat may take 1–2 panels: action + reaction/detail).
- Honor a requested page/panel count.
- Otherwise allocate pages from total beats: typically 2–3 pages of 3–4 panels for an action/tension mini-comic.
  A 3–4 beat gag can be 1 page; a long full manga follows chapter pacing.
- Give the climax or focal moment the dominant panel, often on the final page's bottom or full-bleed panel.
- End pages on a beat that pulls the reader forward (reaction, reveal, or tension spike).

## 6. Continuity Across Pages
- Keep Step 0 `Character:` locks verbatim on every page; track clothing state per panel in continuity locks.
- Lock set geometry once and restate it in each panel's `Scene:` (core Rule 8).
- Restraint/contact beats: `Hands:` states both wrists and both visible hands/fingers (core Rule 7).

## 7. Verified Example
`examples/EXAMPLE-page-01-spec-and-prompt.md` — 4-panel asymmetric `L2-DOM-BOT` page with evidence header:
`https://raw.githubusercontent.com/sdepo/grok-prompt-helper/v2.3.0/examples/EXAMPLE-page-01-spec-and-prompt.md`
