# Example — Page 01 Spec & Copy-Ready Prompt (v2.4.0-rc1)

**Framework Version:** v2.4.0-rc1 · **Project Version:** v0.1 (example)
**Purpose:** demonstrate a 4-panel `M2-DOM-BOT` page using shared page-level `Style:`/`Scene:`/`Atmosphere:`, plain-language layout tiers, `Camera:` → `Scene:` override on change, verbatim Step 0 locks, and a chat-style Surgical Post-Render Fix. Text example only.

## 1. Manuscript Excerpt & Step 0 Cast Locks
> Rain hammers the garage shutter. Mara steps into the open doorway holding a dented metal case. Juno sets down his wrench and lifts the latches. Inside, nestled in dark foam, rests a palm-sized brass compass with a cracked glass face.

```text
Character: Mara, adult woman, late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build
Character: Juno, adult man, early 30s, shaved head, short dark beard, brown eyes, tall broad-shouldered adult build
```

## 2. Copy-Ready Page 01 Prompt

Pre-Fence Evidence Header (outside the fence, printed first):

```text
Mode: Multi-Panel | Panels: 4/4 (4 distinct Camera: blocks)
Beats: P1 "Mara steps into the open doorway" → Mara stands holding the case · P2 "Juno sets down his wrench and lifts the latches" → fingers lifting latch · P3 "Inside, nestled in dark foam" → both lean over the open case · P4 "palm-sized brass compass with a cracked glass face" → compass inset
Shots: P1 low-angle three-quarter medium-wide shot, 35mm, framed from head to knees · P2 eye-level over-the-shoulder medium shot, 50mm, framed from heads to waists · P3 high-angle wide shot from the side, 35mm, framed from heads to the bench top · P4 overhead extreme close-up, 85mm, tight crop on the compass
Omitted (crop/angle/occlusion): P1 boots (crop), jacket hood (angle); P2 lower bodies (crop), Mara's face (over-the-shoulder); P3 lower legs (bench occlusion) | Scales: metal case = Mara's forearm length; brass compass = palm-sized
```

```text
Style: clean manga linework, black ink, screentone shading, muted blue-gray palette with warm amber accents
Scene: cluttered concrete garage interior with steel workbench in the center, pegboard wall with hung tools, warm hanging work lamp overhead
Atmosphere: warm amber work-lamp light overhead, faint cold blue rain light from the doorway
Portrait page, 4 panels including 1 tiny overlapping inset | Reading order: left-to-right | clean white gutters, thick black borders, no blending between panels | top tier: two side-by-side panels | bottom tier: one full-width dominant panel | tiny overlapping inset on the bottom-right corner of the bottom panel

Top tier, left panel:
Camera: low-angle three-quarter medium-wide shot, 35mm, framed from head to knees
Scene: open garage doorway with rain streaks falling outside, wet concrete threshold, dark street beyond
Character: Mara, adult woman, late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build
Clothes: mustard-yellow rain jacket zipped to the chin, rain droplets on the shoulders, black cargo pants
Hands: left hand gripping the dented metal case handle at her left side; right hand relaxed at her right side
Expression: eyes wide and steady, brows level, lips closed, gaze straight ahead into the garage
Pose: standing centered in the doorway, torso angled three-quarters toward the right, shoulders level, weight evenly on both feet
Atmosphere: cold blue night light outside, warm amber light spilling from inside the garage

Top tier, right panel:
Camera: eye-level over-the-shoulder medium shot, 50mm, framed from heads to waists
Character: Juno, adult man, early 30s, shaved head, short dark beard, brown eyes, tall broad-shouldered adult build
Clothes: navy mechanic coveralls with sleeves rolled to the elbows, gray cotton t-shirt
Hands: left hand resting flat on the metal case lid; right fingers prying the brass latch half-open on the workbench beside a steel wrench
Expression: brows drawn together, eyes focused down on the latch, mouth set straight, gaze on the case
Pose: standing behind the workbench facing three-quarters left, shoulders angled forward, Mara's dark mustard-clad shoulder framing the lower-left foreground

Bottom tier, full-width dominant panel:
Camera: high-angle wide shot from the side, 35mm, framed from heads to the bench top
Character: Juno, adult man, early 30s, shaved head, short dark beard, brown eyes, tall broad-shouldered adult build
Clothes: navy mechanic coveralls with sleeves rolled to the elbows, gray cotton t-shirt
Hands: both hands resting on the near edge of the open dented metal case, left of center
Expression: eyebrows raised high, eyes wide, mouth open, gaze down into the case
Dialogue: "Where did you find this?" — tail to Juno, upper left, clear of faces
Pose: standing on the left side of the frame, torso leaning over the bench, shoulders forward, weight on both legs
Character: Mara, adult woman, late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build
Clothes: mustard-yellow rain jacket zipped to the chin
Hands: both hands empty, clasped together in front of her waist, left of center
Expression: brows drawn together, eyes narrowed, lips pressed tight, gaze down into the case
Pose: standing center-right beside Juno, torso angled toward the case, top of her head reaching Juno's shoulder

Tiny overlapping bottom-right inset:
Camera: overhead extreme close-up, 85mm, tight crop on the compass
Scene: dark foam lining inside the open metal case, a palm-sized round brass compass with a cracked glass face resting in a cut-out slot
Atmosphere: warm amber highlight on the brass
```

## 3. Outside-Fence Notes & Surgical Fix Example
- `[Assumed — confirm]` Mara's jacket is mustard-yellow and Juno wears navy coveralls.
- `[Suggested dialogue — revise/drop?]` "Where did you find this?" for Juno.
- **Delivery:** Grok Imagine Quality mode (Image 2.0), **2:3 (Poster)**.

**Example Surgical Post-Render Fix (Image-Edit Mode, render attached):**
- `Fix target: Top-right panel — Juno's right hand merged with the wrench instead of lifting the case latch | Locked: all other panels, faces, wardrobe, lighting`
```text
Edit the attached image. Keep the 4-panel layout, faces, wardrobe, lighting, and all other panels unchanged.
Change only (top-right panel): place the steel wrench flat on the workbench to the right of the case, and show Juno's right fingers clearly gripping and lifting the metal case's brass latch half-open.
```
