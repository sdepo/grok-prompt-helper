# Mode S — Standalone Image & Reference Reproduction / Remix

Load with core `SKILL.md`. Core grammar, 4-line evidence header, Step 0 gate (incl. reference images), Rules 1–10, and Surgical Fixes always apply.
Proof-of-load codes (print one after `Loaded: modes/single-image.md | Code:`): `S1-HERO` · `S2-TWO-SHOT` · `S3-REMIX-LOCK` · `S4-DETAIL-ECU`.

## 1. Framing Codes
- `S1-HERO` — one character as the clear focal point; low, eye-level, or high angle chosen for mood; crop stated explicitly.
- `S2-TWO-SHOT` — two characters in one frame; spatial anchor order (supporting figure first), pairwise height lock in `Pose:`.
- `S3-REMIX-LOCK` — reference-driven reproduction/remix with PRESERVE/CHANGE lists and aspect-ratio lock (Section 4).
- `S4-DETAIL-ECU` — extreme close-up on an object, hands, restraint, or contact; describe only what is in the tight crop.

## 2. Creative Intent Anchor (2–3 lines above the header)
```text
Intent: focal point = <subject/detail> | mood = <tone> | lighting contrast = <e.g., warm rim light vs. cold blue fill>
Aspect ratio: <e.g., 2:3 portrait | 16:9 landscape | 1:1> (remix: match source / crop / outpaint)
```

## 3. Standalone Prompt Grammar
Order: `Style:` → `Camera:` → `Scene:` → per character `Character:` `Clothes:` `Hands:` `Expression:` `Dialogue:` `Pose:` → `Location:` → `Atmosphere:`.
One photographable freeze-frame; state the crop in `Camera:` and apply the Visibility Filter to `Clothes:`, `Hands:`, and `Expression:` together
(no footwear/lower body in waist/chest-up crops; no wrist grip in a neck-and-shoulders crop unless the crop is widened; no `Expression:` in a hands-only ECU).
Sequential standalone frames without a reference image rely on the full verbatim `Character:` + `Clothes:` locks in every frame (no backward pointers).
When a later frame places a removed garment or moved prop onto a surface, mark that surface `"empty"`/`"bare"` in the earlier frames (transfer surfaces only).
Output the copy-paste text prompt only; do not auto-generate a preview image unless the user asks for one.
When image-to-image or a reference attachment is used, generate the lead-up frame first and attach it as a visual reference to lock faces, hair, and clothing colors.

Example (`S1-HERO`):

```text
Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)
Beats: P1 "Mara arrives at Juno's garage" → Mara stands in the open doorway holding the case
Shots: P1 low-angle three-quarter medium-wide shot, 35mm, framed from head to knees
Omitted (crop/angle/occlusion): Mara hood (back, angle), boots (crop) | Scales: metal case = Mara's forearm length
```

```text
Style: clean manga linework, black ink, screentone shading, muted blue-gray palette with warm amber accents
Camera: low-angle three-quarter medium-wide shot, 35mm, framed from head to knees
Scene: open garage doorway, rain streaks falling outside, wet concrete threshold
Character: Mara, adult woman, late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build
Clothes: mustard-yellow rain jacket zipped to the chin, rain droplets on the shoulders, black cargo pants
Hands: left hand gripping the metal case handle at her left side; right hand relaxed at her right side
Expression: eyes wide and steady, brows level, lips closed, gaze straight ahead into the garage
Pose: standing centered in the doorway, torso angled three-quarters toward the right, shoulders level, weight evenly on both feet, legs straight and slightly apart
Atmosphere: cold blue night light outside, warm amber light spilling from inside the garage
```

## 4. Reference Image Reproduction / Remix (`S3-REMIX-LOCK`)
1. **Sub-mode (state one):** `Same composition, change X` (keep framing/pose, change named traits) or `Same character, new scene` (keep identity/outfit, new setting/pose/camera).
2. **Reference roles:** label each supplied image `identity`, `pose`, `outfit`, `composition`, or `style`. If references conflict, state precedence
   (e.g., `identity > outfit > pose > composition > style`, adjusted to the user's request).
3. **Observed vs. hidden:** list **Observed details** (visible in the reference) separately from **Hidden/occluded details**
   (cropped, turned away, covered). Mark unclear regions `[unclear — confirm]`; never invent unseen clothing, anatomy, or props.
   Before locking outfit, pose, or props, closely inspect each reference: zoom/crop it if an inspection tool is available, otherwise run an explicit
   second close-read pass. The initial inline preview alone does not count as inspected.
4. **`PRESERVE` vs. `CHANGE`:** PRESERVE lists kept traits briefly (do not fight the reference pixels by re-describing everything);
   CHANGE lists each changed trait hyper-literally (exact color, garment, position, contact).
5. **Aspect-Ratio Lock:** `match source` (default) or state the new ratio and whether to crop or outpaint.
6. **Style note:** recreate pose, composition, and identity — not a specific artist's signature rendering; use a descriptive style instead.
7. **Gate:** apply core Step 0 canon/age/real-person checks to every person in the reference images.
8. Fence order (core T20/T21 retakes): `Style:` → reference directive + PRESERVE/KEEP · CHANGE (· FINAL STATE) → `Camera:` → `Scene:` → character blocks → `Atmosphere:`.

Remix skeleton (outside-fence notes first, then header, then fence):
```text
Sub-mode: Same composition, change X | Refs: #1 identity+composition | Aspect: match source
Observed: <visible traits> | Hidden/occluded: <regions> [unclear — confirm]
PRESERVE: <brief kept traits> | CHANGE: <hyper-literal changes>
```

## 5. Single-Image Story Panel (optional)
When the user wants a standalone comic/story panel rather than a plain illustration, allow 1–2 short speech bubbles
(`Dialogue:` right after the speaker's `Expression:`, before `Pose:`) plus an optional `Bottom caption:` line for narrative punch.

## 6. Fixes After a Render
Use core **Surgical Post-Render Fixes**: diagnose (`Fix target | Locked`), choose Image-Edit Mode (render attached) or Prompt Regen Mode,
1–2 changes per pass, 2-strike fallback.
