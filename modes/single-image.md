# Mode S — Standalone Image & Reference Reproduction / Remix

Load with core `SKILL.md`. Core grammar, 4-line evidence header, Step 0 locks (incl. references), Rules 1–10, prompt-only default, and Surgical Fixes always apply.
Proof-of-load codes (`Loaded: modes/single-image.md | Code:`): `S1-HERO` · `S2-TWO-SHOT` · `S3-REMIX-LOCK` · `S4-DETAIL-ECU`.

## Scope note
Mode S also covers **major-beat standalone highlight frames** (each beat stands alone) and standalone detail frames. Sequential comic pages stay on mode M.

## 1. Framing Codes
- `S1-HERO` — one character as the clear focal point; angle chosen via core Camera Selector (low angle for power, eye-level 3/4 default, high angle for vulnerability); crop stated explicitly.
- `S2-TWO-SHOT` — two characters in one frame; spatial anchor order (supporting figure first), pairwise height lock in `Pose:`.
- `S3-REMIX-LOCK` — reference-driven reproduction/remix with PRESERVE/CHANGE lists and aspect-ratio lock (Section 4).
- `S4-DETAIL-ECU` — extreme close-up on an object, hands, restraint, or contact; describe only what is in the tight crop.

## 2. Creative Intent Anchor (**OUTSIDE THE COPY-PASTE FENCE**, 2–3 lines above the 4-line header)
Never put `Intent:` or `Aspect ratio:` inside the prompt fence; Grok Imagine reads them as image text.
Intent: focal point = <subject/detail> | mood = <tone> | lighting contrast = <e.g., warm rim light vs. cold blue fill>  
Aspect ratio: <e.g., 2:3 portrait | 16:9 landscape | 1:1> (remix: match source / crop / outpaint)

## 3. Standalone Prompt Grammar
Order: `Style:` → `Camera:` → `Scene:` → per character `Character:` `Clothes:` `Hands:` `Expression:` `Dialogue:` `Pose:` → `Location:` → `Atmosphere:` (→ `Bottom caption:`).
One photographable freeze-frame; `Camera:` crop governs all visual fields per core Rule 4, and sequential standalone frames follow core Step 0 verbatim locks and pre-transfer surface rules.

Example (`S1-HERO`), full 3-part layout: (1) Intent + aspect ratio, (2) 4-line header, (3) the single copy-paste prompt fence (`Style:` → ... → `Atmosphere:`), which follows the header directly:

1. Intent + aspect ratio (**OUTSIDE THE COPY-PASTE FENCE**):

Intent: focal point = Mara arriving at the garage doorway | mood = tense anticipation | lighting contrast = warm amber interior vs. cold blue night  
Aspect ratio: 2:3 portrait

2. 4-line Pre-Fence Evidence Header (**OUTSIDE THE COPY-PASTE FENCE**):

Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)  
Beats: P1 "Mara arrives at Juno's garage" → Mara stands in the open doorway holding the case  
Shots: P1 low-angle three-quarter medium-wide shot, framed from head to knees  
Omitted (crop/angle/occlusion): Mara hood (back, angle), boots (crop) | Scales: metal case = Mara's forearm length

```text
Style: clean manga linework, black ink, screentone shading, muted blue-gray palette with warm amber accents
Camera: low-angle three-quarter medium-wide shot, framed from head to knees
Scene: open garage doorway, rain streaks falling outside, wet concrete threshold
Character: Mara, woman in her late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build
Clothes: mustard-yellow rain jacket zipped to the chin, rain droplets on the shoulders, black cargo pants
Hands: left hand gripping the metal case handle at her left side; right hand relaxed at her right side
Expression: eyes wide and steady, brows level, lips closed, gaze straight ahead into the garage
Pose: standing centered in the doorway, torso angled three-quarters toward the right, shoulders level, weight evenly on both feet, legs straight and slightly apart
Atmosphere: cold blue night light outside, warm amber light spilling from inside the garage
```

## 4. Reference Image Reproduction / Remix (`S3-REMIX-LOCK`)
1. **Sub-mode (state one):** `Same composition, change X` (keep framing/pose, change named traits) or `Same character, new scene` (keep identity/outfit, new setting/pose/camera).
2. **Reference roles:** label each supplied image with one or more roles—`identity`, `pose`, `outfit`, `setting`, `prop`, `composition`, or `style`—and state precedence if references conflict (e.g., `identity > outfit > pose > setting/prop > composition > style`).
3. **Observed vs. hidden:** list **Observed details** separately from **Hidden/occluded details**. Mark unclear regions `[unclear — confirm]`; never invent unseen clothing, anatomy, or props. Closely inspect each reference (zoom/crop if a tool is available, else run an explicit second close-read pass); the initial inline preview alone does not count as inspected.
4. **`PRESERVE` vs. `CHANGE`:** PRESERVE lists kept traits briefly (don't fight reference pixels); CHANGE lists each changed trait hyper-literally.
5. **Aspect-Ratio Lock:** `match source` (default) or state new ratio and crop/outpaint.
6. **Style note:** recreate pose, composition, and identity with a descriptive style—not a specific artist's signature rendering.
7. **Cast locks:** apply core Step 0 canon and 18+ age locks to every person in reference images.
8. **Fence order:** `Style:` → reference directive + PRESERVE/KEEP · CHANGE (· FINAL STATE) → `Camera:` → `Scene:` → character blocks → `Atmosphere:`.

Remix skeleton (plain-text outside-fence notes, then the plain-text 4-line header, then the one fence; `PRESERVE:`/`CHANGE:` go only inside the fence, per item 8):

Sub-mode: Same composition, change X | Refs: #1 identity+composition | Aspect: match source  
Observed: <visible traits> | Hidden/occluded: <regions> [unclear — confirm]

## 5. Single-Image Story Panel (optional)
For a standalone comic/story panel, allow 1–2 short speech bubbles (`Dialogue:` right after speaker's `Expression:`, before `Pose:`) plus an optional `Bottom caption:`. When more than one speaker appears, tie each line to its visible speaker, screen side, and tail endpoint (e.g., `Dialogue: "Wait." — above the woman in the mustard jacket at frame-right, tail ending beside her mouth`).

## 6. Fixes After a Render
Use core **Surgical Post-Render Fixes** (diagnose `Fix target | Locked`, Image-Edit Mode vs. Prompt Regen Mode, 1–2 changes, 2-strike fallback). Ground an image edit by panel plus a visible trait (e.g., `bottom-left panel, woman in the mustard jacket`), not a bare character name. If no render is attached, use the text-only fallback: patch the available prompt (or label a reconstruction) in Prompt Regen Mode.
