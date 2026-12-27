# Example — Page 01 Spec & Copy-Ready Prompt (v2.4.7)

**Framework Version:** v2.4.7 · **Project Version:** v0.1 (example)
**Purpose:** demonstrate a 4-panel `M2-DOM-BOT` page using shared page-level `Style:`/`Scene:`/`Atmosphere:`, plain-language layout tiers, `Camera:` → `Scene:` override on change, verbatim Step 0 locks, decisive prop sizes written inside the fence, and a chat-style Surgical Post-Render Fix. Text example only.

## 1. Manuscript Excerpt & Step 0 Cast Locks
> Rain hammers the garage shutter. Mara steps into the open doorway holding a dented metal case. Juno sets down his wrench and lifts the latches. Inside, nestled in dark foam, rests a palm-sized brass compass with a cracked glass face.

```text
Character: Mara, woman in her late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build
Character: Juno, man in his early 30s, shaved head, short dark beard, brown eyes, tall broad-shouldered adult build
```

## 2. Copy-Ready Page 01 Prompt

Pre-Fence Evidence Header (outside the fence, printed first):

```text
Mode: Multi-Panel | Panels: 4/4 (4 distinct Camera: blocks)
Beats: P1 "Mara steps into the open doorway" → Mara stands holding the case · P2 "Juno sets down his wrench and lifts the latches" → fingers lifting latch · P3 "Inside, nestled in dark foam" → both lean over the open case · P4 "palm-sized brass compass with a cracked glass face" → compass inset
Shots: P1 low-angle three-quarter medium-wide shot, framed from head to knees · P2 eye-level over-the-shoulder medium shot, framed from heads to waists · P3 high-angle wide shot from the side, framed from heads to the bench top · P4 overhead extreme close-up, tight crop on the compass
Omitted (crop/angle/occlusion): P1 boots (crop), jacket hood (angle); P2 lower bodies (crop), Mara's face (over-the-shoulder); P3 lower legs (bench occlusion) | Scales: metal case = Mara's forearm length; brass compass = palm-sized
```

```text
Style: clean colored comic art, crisp ink outlines, flat cel shading, muted blue-gray palette with warm amber accents
Scene: cluttered concrete garage interior with steel workbench in the center, pegboard wall with hung tools, warm hanging work lamp overhead
Atmosphere: warm amber work-lamp light overhead, faint cold blue rain light from the doorway
Portrait page, 4 panels including 1 tiny overlapping inset | Reading order: left-to-right | clean white gutters, thick black borders, no blending between panels | top tier: two side-by-side panels | bottom tier: one full-width dominant panel | tiny overlapping inset on the bottom-right corner of the bottom panel

Top tier, left panel:
Camera: low-angle three-quarter medium-wide shot, framed from head to knees
Scene: open garage doorway with rain streaks falling outside, wet concrete threshold, dark street beyond
Character: Mara, woman in her late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build
Clothes: mustard-yellow rain jacket zipped to the chin, rain droplets on the shoulders, black cargo pants
Hands: Mara's left hand gripping the handle of a dented metal case the length of her forearm, held at her left side; right hand relaxed at her right side
Expression: eyes wide and steady, brows level, lips closed, gaze straight ahead into the garage
Pose: standing centered in the doorway, torso angled three-quarters toward the right, shoulders level, weight evenly on both feet
Atmosphere: cold blue night light outside, warm amber light spilling from inside the garage

Top tier, right panel:
Camera: eye-level over-the-shoulder medium shot, framed from heads to waists
Scene: steel workbench in the center of the garage, the closed dented metal case resting on it, a steel wrench lying flat on the workbench a palm-width to the right of the case
Character: Juno, man in his early 30s, shaved head, short dark beard, brown eyes, tall broad-shouldered adult build
Clothes: navy mechanic coveralls with sleeves rolled to the elbows, gray cotton t-shirt
Hands: Juno's left hand resting flat on the metal case lid; right thumb hooked under the half-raised brass latch, index finger on its top edge
Expression: brows drawn together, eyes focused down on the latch, mouth set straight, gaze on the case
Pose: standing behind the workbench facing three-quarters left, shoulders angled forward, a mustard-yellow jacket shoulder from the foreground figure framing the lower-left foreground

Bottom tier, full-width dominant panel:
Camera: high-angle wide shot from the side, framed from heads to the bench top
Scene: open dented metal case on the steel workbench, dark foam lining inside, a palm-sized round brass compass with a cracked glass face nestled in a cut-out slot
Character: Juno, man in his early 30s, shaved head, short dark beard, brown eyes, tall broad-shouldered adult build
Clothes: navy mechanic coveralls with sleeves rolled to the elbows, gray cotton t-shirt
Hands: both of Juno's hands resting on the near edge of the open case, at frame-left
Expression: eyebrows raised high, eyes wide, mouth open, gaze down into the case
Pose: standing on the left side of the frame, torso leaning over the bench, shoulders forward, weight on both legs
Character: Mara, woman in her late 20s, short choppy black hair with a white streak at the left temple, sharp gray eyes, petite adult build
Clothes: mustard-yellow rain jacket zipped to the chin
Hands: both of Mara's hands empty, clasped together in front of her waist, at frame-right
Expression: brows drawn together, eyes narrowed, lips pressed tight, gaze down into the case
Pose: standing on the right side of the frame beside Juno, torso leaning forward and angled toward the case

Tiny overlapping bottom-right inset:
Camera: overhead extreme close-up, tight crop on the compass
Scene: dark foam lining inside the open metal case, a palm-sized round brass compass with a cracked glass face resting in a cut-out slot
Atmosphere: warm amber highlight on the brass
```

## 3. Outside-Fence Notes & Surgical Fix Example
- `[Assumed — confirm]` Mara's jacket is mustard-yellow and Juno wears navy coveralls.
- `[Assumed — confirm]` The steel workbench is a staging surface for the open pitch (the manuscript names the garage, wrench, and case, but no workbench).
- `[Suggested dialogue — revise/drop?]` none added on this page.
- **Delivery:** Grok Imagine Quality mode (Image 2.0), **2:3 (Poster)**.

**Example Surgical Post-Render Fix (Image-Edit Mode, render attached):**
- `Fix target: Top-right panel — the man's right hand merged with the wrench instead of lifting the case latch | Locked: all other panels, faces, wardrobe, lighting`
```text
Edit the attached image. Keep the 4-panel layout, faces, wardrobe, lighting, and all other panels unchanged.
Change only (top-right panel, man in the navy coveralls): place the steel wrench flat on the workbench a palm-width to the right of the case, and show his right thumb hooked under the half-raised brass latch, index finger on its top edge.
```

**Text-only fallback (no render attached):** revise the top-right panel's `Scene:` and `Hands:` lines in the page prompt above to match the fix target, keep every other line byte-identical, and deliver the full page fence again.
