# Page 01 Copy-Ready Prompt — <Project Name>

**Framework Version:** v2.4.6 · **Project Version:** v0.1

## Multi-Panel Assembly Order (v2.4.6)
1. 4-line **Pre-Fence Evidence Header** outside the fence (no `✓` checkmarks).
2. One copy-paste code fence:
   - Shared `Style:` → shared `Scene:` → shared `Atmosphere:`
   - Plain-language layout line (panel count, reading order, white-gutter firewall, tiers with `full-width` on single-panel tiers)
   - Per panel: plain tier/position cue (never `PANEL 1`/`INSERT`), `Camera:` → optional panel-local `Scene:` override (setting change, or same-room prop/surface/crop change) → character blocks (`Character:` `Clothes:` `Hands:` `Expression:` → speaker's `Dialogue:` → `Pose:`) → optional `Location:` → optional `Atmosphere:` override (lighting or panel-scoped kinetic effects)
3. Outside-fence notes (`[Assumed — confirm]`, `[Suggested dialogue — revise/drop?]`, and aspect-ratio delivery: `2:3 (Poster)` for portrait pages, or `3:2 (Photo Print)` / `4:3 (Presentation)` only for horizontal two-page spreads).

## Template

```text
Mode: Multi-Panel | Panels: N/N (N distinct Camera: blocks)
Beats: P1 "<≤8-word quote>" → <frozen instant> · P2 ...
Shots: P1 <verbatim Camera: cue> · P2 ...
Omitted (crop/angle/occlusion): <items or none> | Scales: <anchored sizes or none>
```

```text
Style: <verbatim style lock>
Scene: <shared static set geometry>
Atmosphere: <shared lighting/weather>
Portrait page, N panels | Reading order: left-to-right | clean white gutters, thick black borders, no blending between panels | <tier layout>

Top tier, full-width panel:
Camera: <angle, height, shot distance, crop>
Character: <verbatim 15–25 word Step 0 adult anchor>
Clothes: <static visible geometry filtered to crop>
Hands: <L/R, open/gripping, object, contact>
Expression: <concrete brows, eyes, mouth, gaze>
Dialogue: "<short line>" — <placement cue>
Pose: <fixed body configuration to crop boundary>
```
