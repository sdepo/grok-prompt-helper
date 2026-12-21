# GROK VISUAL DIRECTOR — PROMPT TEMPLATE PACK

> ## PLANNING-TO-OUTPUT MAPPING BANNER (Framework v2.0.4)
>
> **T01–T25 below are planning and directing references, not final output formats.** The **authoritative field order for every final Grok Imagine prompt** is the one in `README.md` (*Prompt field order*) and `project/prompts/TEMPLATE-page-01-prompt.md`:
>
> **`Style:` → `Camera:` → `Scene:` → Character blocks (`Character:`, `Clothes:`, `Hands:`, `Expression:` incl. gaze, `Dialogue:`, `Pose:`) → `Location:` (optional) → `Atmosphere:`**
>
> **v2.0.2:** `Camera:` comes **before** `Scene:` (improved crop compliance in initial live tests: it stopped Grok Imagine cutting off legs and crops). On multi-panel pages each panel opens with `Camera:` as its first line, immediately followed by `Scene:`.
>
> On multi-panel pages, `Style:` comes first, then the layout header, then `Camera:` as the **first line of each panel**, immediately followed by `Scene:`. `Camera:` never contains scene details. Translate any plan made with this pack into that grammar before delivery, emit plain-text labels (drop the pack's `**bold**` asterisks), and replace `PANEL` / `INSERT` headings with position + % cues.
>
> | Legacy pack label / structure | Authoritative v2 fence destination |
> | --- | --- |
> | `STYLE` | `Style:` (always first) |
> | `CINEMATIC SCENE OF` (visual thesis) | Fold into `Scene:` as the visible setup |
> | `Identity` (incl. adult age/status) | `Character:` — verbatim Permanent Identity from `visual-bible.md`, explicit adult status, no clothing |
> | `Visible clothes` | `Clothes:` — present state from `continuity-locks.md` (fallback: Default Scene Wardrobe) |
> | `Hands` | `Hands:` |
> | `Expression` + `Gaze` | `Expression: <facial expression>, gaze <direction/target>` |
> | `Dialogue` | `Dialogue:` (inside the speaker's character block) |
> | `DISTINCTIVE` | Planning only (focal priority is [Internal QC only]); the crop that emphasizes it goes in `Camera:` |
> | `POSE / CAMERA` | Split: body state → `Pose:`; viewpoint → `Camera:` (placed before `Scene:` in v2.0.2) |
> | `ACTION STATE` | `Pose:` (one frozen instant) |
> | `SPATIAL LAYERS` (foreground/midground/background, left/center/right) | Environment layers → `Scene:`; character left/center/right placement → `Pose:` |
> | `Vector` (attention / weapon / motion direction) | Gaze vector → `Expression:`; body, limb, or weapon direction → `Pose:`; environmental motion → `Scene:` |
> | `Effects` (speed lines, suspended debris, particles) | Environmental effects → `Scene:`; effects attached to a body → `Pose:`; light/air effects → `Atmosphere:` |
> | `Focus` (sharp/soft focus) | `Camera:` |
> | Head direction / head turn | `Pose:`; gaze/eyeline → `Expression:` |
> | `SCENE` (pack: location + atmosphere) | Split: environment/objects → `Scene:`; broader anchor → `Location:`; light/weather/air → `Atmosphere:` |
> | `Environment:` | `Scene:` (or `Location:` if a broader anchor) |
> | `Lighting:` | `Atmosphere:` |
> | `Composition:` | `Camera:` (framing/crop); character placement → `Pose:` |
> | `Subject:` | `Character:` + `Pose:` |
> | `Action:` | `Pose:` as a frozen state (no process verbs) |
> | `CONSTRAINTS` | Short positive phrasing inside the relevant field; otherwise internal QC only |
> | `### PANEL n — [FUNCTION]` / `### INSERT A` headings | Position + % cues, e.g., `Top-left (48% W × 46% H)`, `Bottom-right inset (22% W × 20% H, overlapping …)` |
> | Panel count "3 major + 0–2 inserts" | 3–4 panels default; 5 (3 major + 2 overlapping inserts) only as a documented exception |
>
> **Adult status:** mandatory explicit adult-status framing (e.g., "adult woman, late 20s") overrides any legacy "when relevant" phrasing in T01–T18, including the Universal Character Block's "[adult age/status when relevant]".
>
> **Load on demand:** do not load this whole pack every turn; load only the T-sections a task needs (see `SKILL.md`).

## PURPOSE

These templates are production tools, not rigid forms.

The Visual Director should:

1. Understand the requested scene.
2. Decide whether it should be one still, several sequential stills, or a comic page.
3. Select the closest template.
4. Replace narrative/process language with visible-state language.
5. Output complete copy-ready prompts.

Do not force every field into every prompt. Include a field only when it improves the resulting image.

---

# UNIVERSAL DIRECTOR RULES

## ORDER OF OPERATIONS

Before writing a prompt:

**STORY IDEA**
↓
**IDENTIFY VISUAL BEATS**
↓
**CHOOSE IMAGE COUNT**
↓
**CHOOSE TEMPLATE**
↓
**WRITE EACH BEAT AS ONE FROZEN STATE**
↓
**CHECK CONTINUITY**
↓
**OUTPUT COPY-READY PROMPTS**

---

# UNIVERSAL PROMPT ORDER

Preferred order:

### STYLE
The global visual language.

### CINEMATIC SCENE OF
The visual thesis: one frozen image.

### CHARACTER BLOCKS
Appearance, visible clothing, hands, expression, gaze.

### DISTINCTIVE
The single thing the viewer should immediately understand.

### POSE / CAMERA
Body state followed by camera placement.

### SPATIAL LAYERS
Foreground / midground / background / vector / eyeline.

### SCENE
Visible location and atmosphere.

### ACTION STATE
The single instant represented.

### CONSTRAINTS
Only probable failure-prevention instructions.

---

# UNIVERSAL CHARACTER BLOCK

**Character: [NAME]**  
Identity: [adult age/status when relevant], [skin], [face], [eyes], [nose/mouth when distinctive], [hair], [build/proportions].  
Visible clothes: [ONLY garments and layers actually visible in this image].  
Hands: [state/location of each visible hand and any object contact].  
Expression: [facial state].  
Gaze: [exact subject/direction of attention].  
Dialogue: “[only when image text is important].”

Repeat the complete block independently for every major character.

Do not write:

- same outfit
- same hairstyle
- still wearing
- again
- as before

Repeat the useful visual information.

---

# UNIVERSAL STATE GRAMMAR

Describe **what exists in the frame**, not the process that produced it.

Avoid:

“she turns toward him”

Prefer:

“torso facing away from him; head turned over her right shoulder; eyes fixed on his face”

Avoid:

“he raises the gun”

Prefer:

“right forearm horizontal at chest height; pistol aligned toward the doorway”

Avoid:

“her coat blows open”

Prefer:

“coat panels spread behind her, inner lining visible, lower hem angled horizontally in the wind”

Avoid:

“the glass shatters”

Prefer:

“window broken outward; suspended glass fragments across the backlight”

---

# TEMPLATE 01 — CHARACTER HERO / FULL-BODY INTRODUCTION

## USE WHEN

The main goal is showing:

- a character
- canon appearance
- an outfit
- a redesign
- a costume
- a new visual style

Usually **one image**.

## DIRECTOR PRIORITY

The character silhouette and clothing must read immediately.

Avoid unnecessary story action.

## TEMPLATE

**Style:**  
[medium], [line/render style], [shading], [palette], [lighting].

**Cinematic scene of:**  
[NAME] standing [location/state], shown as a clear full-body character-focused image.

**Character: [NAME]**  
Identity: [description].  
Visible clothes: [literal garment construction from head to foot].  
Hands: [clear resting/holding state].  
Expression: [expression].  
Gaze: [direction].

**Distinctive:**  
[one immediately recognizable feature, garment, silhouette, prop, or expression].

**Pose / camera:**  
[weight distribution, torso angle, leg position, head direction].  
Camera: [full-body], [eye level / slight low angle], [distance].

**Spatial layers:**  
Foreground: [optional framing].  
Midground: [character].  
Background: [simple readable environment].

**Scene:**  
Location: [visible surroundings].  
Atmosphere: [light/air/palette].  
Action state: [stationary frozen pose].

---

# TEMPLATE 02 — OUTFIT / COSTUME SHOWCASE

## USE WHEN

The clothing itself is the important subject.

Usually one image, or multiple independent views when comparing outfits.

## IMPORTANT RULE

Do not describe hidden layers.

Do not rely on:

“her canonical outfit”

Describe the actual garment.

## TEMPLATE

**Style:**  
[style block].

**Cinematic scene of:**  
[NAME] in [environment], with the complete visible outfit unobstructed and readable.

**Character: [NAME]**  
Identity: [appearance/build].  
Visible clothes:  
- [upper garment: cut/material/color/length/fastening]
- [lower garment]
- [legwear]
- [footwear]
- [accessories]
Hands: [state].  
Expression: [state].  
Gaze: [direction].

**Distinctive:**  
The outfit silhouette and [most recognizable clothing feature].

**Pose / camera:**  
[neutral but flattering readable pose].  
Camera: full-body [angle], enough distance to keep footwear in frame.

**Scene:**  
Location: [simple source-appropriate location].  
Atmosphere: [light].

**Action state:**  
Complete outfit clearly visible in one frozen pose.

---

# TEMPLATE 03 — TWO-CHARACTER DIALOGUE

## USE WHEN

Two people talking is visually important.

Usually one still.

## DIRECTOR PRIORITY

Eyelines, interpersonal distance and body orientation carry the conversation.

## TEMPLATE

**Style:**  
[style].

**Cinematic scene of:**  
[CHARACTER A] and [CHARACTER B] positioned [relationship in space], frozen during a conversation.

**Character: A**  
Identity: [...]  
Visible clothes: [...]  
Hands: [...]  
Expression: [...]  
Gaze: directly toward [B / object].

**Character: B**  
Identity: [...]  
Visible clothes: [...]  
Hands: [...]  
Expression: [...]  
Gaze: directly toward [A / object].

**Distinctive:**  
[the emotional relationship readable from posture/expression].

**Pose / camera:**  
A: [body state].  
B: [body state].  
Camera: [two-shot / over-shoulder / profile two-shot], [height], [crop].

**Spatial layers:**  
Foreground: [...]  
Midground: [A and B].  
Background: [...]  
Eyeline: A → B; B → A.

**Scene:**  
Location: [...]  
Atmosphere: [...]

**Action state:**  
A single conversational instant.

**Dialogue:**  
A: “...”  
B: “...”

Only include dialogue when useful.

---

# TEMPLATE 04 — CONFRONTATION / STANDOFF

## USE WHEN

Two or more characters are opposed but the actual strike/action has not happened.

Usually one still.

Excellent for:

- weapons drawn
- interrogation
- verbal standoff
- tense meeting
- duel setup

## VISUAL PRINCIPLE

Use **negative space** and opposing vectors.

## TEMPLATE

**Style:**  
[style].

**Cinematic scene of:**  
[CHARACTER A] on [side], [CHARACTER B] on [opposite side], separated by [distance/object/empty floor].

[Character blocks.]

**Distinctive:**  
The empty space between them and [weapon/object/gaze] establishes the confrontation.

**Pose / camera:**  
A: [braced/static pose].  
B: [contrasting pose].  
Camera: [wide or medium-wide], positioned so both silhouettes remain separate.

**Spatial layers:**  
Foreground: [optional object/silhouette].  
Midground: A and B with uninterrupted space between them.  
Background: [architecture].  
Vector: A’s attention/weapon → B; B’s attention → A.

**Action state:**  
The final tense instant before either side acts.

---

# TEMPLATE 05 — THREE-BEAT ACTION SEQUENCE

## USE WHEN

The user's idea naturally contains:

**setup → event → aftermath**

Default recommendation: **3 prompts**.

## PROMPT 1 — ANTICIPATION

Show the condition immediately before the action.

Useful states:

- braced posture
- weapon ready
- object at edge of failure
- suspicious eyeline
- empty space where action will occur
- environmental tension

Do NOT depict the event yet.

### FRAME TEMPLATE

**Style:** [shared style]

**Cinematic scene of:**  
[one anticipatory state].

[Character blocks.]

**Distinctive:**  
[visual clue that something is about to happen].

**Pose / camera:**  
[stable pre-action pose].  
Camera: [establishing geometry].

**Action state:**  
The quiet instant immediately before [event].

---

## PROMPT 2 — PEAK ACTION

Show the **single most visually decisive instant**.

Not the beginning and ending.

Choose one:

- closest near-miss
- point of impact
- maximum extension
- sudden recoil
- object suspended midair

### FRAME TEMPLATE

**Cinematic scene of:**  
[precise peak state].

**Distinctive:**  
[one decisive visual event].

**Pose / camera:**  
[peak body configuration].  
Camera: [more dynamic than Prompt 1].

**Vector:**  
[source] → [path] → [destination].

**Action state:**  
The peak frozen instant of [event].

---

## PROMPT 3 — CONSEQUENCE

Show what has changed.

Examples:

- collapsed object/person
- altered expression
- damaged environment
- changed eyeline
- realization
- silence after movement

**Action state:**  
The first quiet instant after the event.

---

# TEMPLATE 06 — PROJECTILE / NEAR-MISS ACTION

## USE WHEN

Bullets, arrows, thrown objects, debris, energy blasts or other fast objects pass close to a subject.

Usually:

- one peak-action still
or
- anticipation → near-miss → aftermath

## CRITICAL REQUIREMENT

Define the object's geometry.

Never just:

“bullets flying everywhere.”

## TEMPLATE

**Style:**  
[action-appropriate style].

**Cinematic scene of:**  
[subject] in a frozen evasive/reaction state as [number/type of projectile] crosses the frame.

**Character:**  
[full block].

**Distinctive:**  
[nearest projectile/object] passing [exact relation] to [specific part of subject/environment].

**Pose / camera:**  
[body frozen at peak reaction].  
Camera: [dynamic framing].

**Spatial layers:**  
Foreground: [nearest projectile, larger through perspective].  
Midground: [subject].  
Background: [impact location / shooter / architecture].

**Vector:**  
Projectile source: [location].  
Travel direction: [left-to-right / toward camera / diagonal].  
Nearest pass: [specific location relative to subject].  
Impact/end point: [location].

**Effects:**  
[motion streaks / sparks / suspended debris], only where physically relevant.

**Action state:**  
The instant of closest passage.

---

# TEMPLATE 07 — IMPACT / FIGHT CONTACT

## USE WHEN

The visual climax is physical contact.

Examples:

- punch
- kick
- tackle
- collision
- sword clash
- object impact

## RULE

Show either:

**PRE-CONTACT**
or
**CONTACT**
or
**POST-CONTACT**

Do not combine all three.

## CONTACT TEMPLATE

**Style:**  
[style].

**Cinematic scene of:**  
[A and B] frozen at the exact point of contact.

**Character A:**  
[pose, contacting limb/object].

**Character B:**  
[body configuration caused by current contact state].

**Distinctive:**  
The exact contact point: [fist against cheek / blades crossed / shoulder into torso].

**Pose / camera:**  
[clear silhouettes].  
Camera: angle where the point of contact remains visible rather than hidden behind bodies.

**Vector:**  
A → contact point → B.

**Effects:**  
Use limited impact lines, clothing displacement, dust or debris as appropriate.

**Action state:**  
Exact contact frame.

---

# TEMPLATE 08 — CHASE / PURSUIT

## USE WHEN

Movement across an environment matters.

Usually best as:

- one strong chase image
or
- 3 beats: pursuit established → obstacle → escalation

## RULE

A chase image needs **direction**.

## TEMPLATE

**Style:**  
[style].

**Cinematic scene of:**  
[LEAD CHARACTER] at [position], [PURSUER] at [position], both aligned along a clear travel direction.

[Character blocks.]

**Distinctive:**  
The spatial gap between pursuer and target.

**Pose / camera:**  
Lead: [running/leaping state described as body configuration].  
Pursuer: [state].  
Camera: [side tracking / low front three-quarter / rear pursuit].

**Spatial layers:**  
Foreground: [passing architecture/object].  
Midground: lead subject.  
Background: pursuer/environment.

**Vector:**  
All major lines lead [direction].

**Action state:**  
One instant during pursuit.

---

# TEMPLATE 09 — REACTION / REALIZATION

## USE WHEN

The important image is the character understanding something.

Usually one still.

Often works as the final image of a sequence.

## RULE

Do not write:

“she realizes…”

Show the body/face evidence.

## TEMPLATE

**Style:**  
[style].

**Cinematic scene of:**  
[character] frozen in the first instant of recognition after seeing [revealing object/person].

**Character:**  
Identity: [...]  
Visible clothes: [...]  
Hands: [paused current state].  
Expression: [eyes, eyebrows, mouth explicitly].  
Gaze: directly toward [reveal].

**Distinctive:**  
The changed eyeline connecting the character to the reveal.

**Pose / camera:**  
[body stopped mid-state].  
Camera: [medium reaction shot / low reveal / over-object framing].

**Spatial layers:**  
Foreground: [revealing object, if useful].  
Midground: character.  
Background: [...]

**Action state:**  
The silent instant in which the visual relationship becomes clear.

---

# TEMPLATE 10 — REVEAL THROUGH FOREGROUND

## USE WHEN

The viewer should discover something at nearly the same time as the character.

Especially useful for:

- fallen person
- hidden object
- unexpected visitor
- monster reveal
- evidence
- comedic reveal

## TEMPLATE

**Style:**  
[style].

**Cinematic scene of:**  
[main character] visible beyond [foreground reveal].

**Foreground:**  
[revealing object/person] occupies [portion] of the frame, [sharp/soft focus].

**Midground:**  
[main character] with eyeline clearly landing on the foreground subject.

**Background:**  
[location/context].

**Distinctive:**  
The foreground object changes the meaning of the scene.

**Pose / camera:**  
Camera positioned [low / behind object / over shoulder], forcing the viewer to look past the reveal toward the reaction.

**Action state:**  
Everything stationary at the first instant after the reveal becomes visible.

---

# TEMPLATE 11 — CHANGE-OF-STATE / TRANSFORMATION SEQUENCE

## USE WHEN

Something visibly changes over time:

- costume change
- transformation
- damage accumulation
- environment alteration
- machinery opening
- character changing form

Usually **3 prompts**.

## STRUCTURE

### A — BEFORE
Complete initial state.

### B — MIDPOINT
One stable transitional configuration.

### C — AFTER
Complete final state.

## RULE

The midpoint must itself be photographable.

Avoid:

“halfway through changing.”

Instead specify exactly what is where.

## TEMPLATE

### BEFORE
Visible clothes/body/object: [complete initial configuration].

### MIDPOINT
Visible state:
[item A at specific position]
[item B absent/visible]
[item C currently positioned here]
Hands: [exact contact]
Body: [exact pose]

### AFTER
Complete final configuration.

Do not use the words “same as before” between prompts.

Repeat continuity information.

---

# TEMPLATE 12 — RESTRAINT / CAPTURE STATE

## USE WHEN

The important visual relationship involves:

- handcuffs
- rope
- chair restraint
- held wrists
- confinement
- guard/prisoner staging

## DIRECTOR PRIORITY

Mechanical clarity.

The viewer must understand **what connects to what**.

## TEMPLATE

**Style:**  
[style].

**Cinematic scene of:**  
[adult character] positioned [location], with [restraint] visibly connecting [body part] to [body part/object].

**Character:**  
[identity].  
Visible clothes: [...]  
Hands: [exact orientation and location].  
Expression: [...]  
Gaze: [...]

**Distinctive:**  
[restraint geometry].

**Pose / camera:**  
[body configuration resulting from current restraint state].  
Camera: angle where the connecting restraint remains visible.

**Spatial layers:**  
[as needed].

**Action state:**  
A stable restrained pose, one frozen moment.

Avoid vague process wording such as:
“being tied up”
“being dragged”
“being handcuffed”

Prefer:
“wrists together behind her lower back inside silver cuffs”
“ankles connected by a short chain”
“right wrist secured to the chair arm”

---

# TEMPLATE 13 — COMEDIC MISUNDERSTANDING / VISUAL PUNCHLINE

## USE WHEN

The humor depends on the viewer understanding one thing and then discovering another.

Best as **2–3 images** or a comic page.

## STRUCTURE

### SETUP
Establish apparently obvious interpretation.

### ESCALATION
Character reacts based on that interpretation.

### REVEAL
New visual information changes the meaning.

## RULE

Do not explain the joke in narration.

Stage it.

## REVEAL TEMPLATE

**Distinctive:**  
The object/person newly visible in [foreground/background] explains the earlier event.

**Expression:**  
Character's face shows [annoyance → realization / confidence → embarrassment / etc.] through visible features.

**Camera:**  
Choose a shot wide enough that both the reaction and punchline coexist.

---

# TEMPLATE 14 — ENVIRONMENT / LOCATION REVEAL

## USE WHEN

The setting itself is important.

Examples:

- first arrival
- spaceship interior
- futuristic city
- ruined battlefield
- haunted room
- elaborate headquarters

## TEMPLATE

**Style:**  
[style].

**Cinematic scene of:**  
[character optional] positioned as a scale reference inside [location].

**Distinctive:**  
[the environment's defining visual feature].

**Pose / camera:**  
Character: small, readable silhouette if included.  
Camera: wide establishing view, [height], [perspective].

**Spatial layers:**  
Foreground: [entry framing].  
Midground: [main architectural feature].  
Background: [depth-producing landmark].

**Scene:**  
Location: [literal architectural/environmental pieces].  
Atmosphere: [light, haze, weather, particulate matter].

**Action state:**  
A quiet establishing instant.

---

# TEMPLATE 15 — SUSPENSE / STEALTH

## USE WHEN

What has **not happened yet** is important.

Useful for:

- sneaking
- stalking
- hiding
- approaching danger
- horror setup

## VISUAL PRINCIPLE

Use partial information, occlusion and negative space.

## TEMPLATE

**Style:**  
[style].

**Cinematic scene of:**  
[subject] positioned [place], while [threat/clue] is partially visible [location].

**Character:**  
[block].

**Distinctive:**  
[small clue viewers notice before/with character].

**Pose / camera:**  
[controlled stationary/cautious body configuration].  
Camera: [concealed/over-shoulder/wide].

**Spatial layers:**  
Foreground: [door frame/object creating concealment].  
Midground: [subject].  
Background: [threat/clue].

**Lighting:**  
Use light to separate the relevant information rather than illuminating everything equally.

**Action state:**  
The instant before discovery.

---

# TEMPLATE 16 — MULTI-CHARACTER GROUP

## USE WHEN

Three or more characters share a frame.

## RULE

Localization becomes critical.

Do not write one paragraph containing attributes for everyone.

## TEMPLATE

**Style:** [style]

**Cinematic scene of:**  
[group arrangement].

### Character A — LEFT
[complete block]

### Character B — CENTER
[complete block]

### Character C — RIGHT
[complete block]

**Distinctive:**  
[central subject or group relationship].

**Pose / camera:**  
Specify position and body orientation independently.

**Spatial layers:**  
Explicitly map each person.

Example:

Foreground left: A.  
Midground center: B.  
Midground right: C.  
Background doorway: D.

Do not rely only on names to establish position.

---

# TEMPLATE 17 — OVER-THE-SHOULDER / POV INFORMATION SHOT

## USE WHEN

The audience needs to understand what a character is looking at.

Useful for:

- screens
- letters
- evidence
- another character
- distant threat
- object discovery

## TEMPLATE

**Style:**  
[style].

**Cinematic scene of:**  
[foreground character] viewed from behind/over shoulder, looking toward [subject].

**Foreground:**  
[shoulder/head/hand framing].

**Midground/background:**  
[the thing being observed].

**Gaze/vector:**  
Create a clear line from foreground subject to focal object.

**Focus:**  
Specify whether observer or observed subject is sharper.

**Action state:**  
One viewing instant.

---

# TEMPLATE 18 — DETAIL / INSERT SHOT

## USE WHEN

A small visual fact deserves its own frame or comic inset.

Examples:

- eye widening
- finger near trigger
- cuff chain
- cracked glass
- key entering lock
- object dropping
- shoe at edge
- phone screen

## TEMPLATE

**Style:**  
Match parent scene exactly.

**Cinematic insert of:**  
[one object/body detail].

**Distinctive:**  
[exact information this insert communicates].

**Camera:**  
Extreme close-up / macro-like crop.

**Background:**  
Minimal and subordinate.

**Action state:**  
One precise physical state.

An insert should answer a storytelling question. Do not add inserts merely for decoration.

---

# TEMPLATE 19 — COMIC / MANGA PAGE

## USE WHEN

Several chronological beats should be experienced together.

## DEFAULT

- **3–4 panels per page by default.**
- **5 panels (3 major + 2 overlapping inserts) only as an explicit, documented exception.**

Prefer a few clearly weighted panels over many equally weighted panels.

## PAGE TEMPLATE (planning → v2 output grammar)

Plan the page here, then serialize it in the authoritative v2 fence grammar. Panels are located by position + % cues (no `PANEL` / `INSERT` headings). Each insert is marked **overlapping** with the region it covers.

**Panel functions (planning labels — keep outside the fence):** Top-left = establishing / anticipation · Top-right = peak action · Bottom full-width = reveal / aftermath · Bottom-right overlapping inset = one eye/hand/object detail.

```text
Style: [medium + rendering language + palette + page treatment]
Orientation | Reading order: left-to-right | Top-left (48% W × 46% H) | Top-right (48% W × 46% H) | Bottom full-width (96% W × 50% H) | Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of the bottom panel) | narrow white gutters between panels

Top-left (48% W × 46% H)
Camera: [camera only — no scene details]
Scene: [visible environment, set pieces, background objects]
Character: [verbatim Permanent Identity incl. explicit adult status]
Clothes: [present-state clothing as visible geometry]
Hands: [...]
Expression: [facial expression], gaze [direction/target]
Dialogue: "[short line]" — optional
Pose: [one frozen state]
Location: [optional — only if distinct from Scene:]
Atmosphere: [...]

Top-right (48% W × 46% H)
Camera: [...]
Scene: [...]
Character: [...]
Pose: [one frozen state]

Bottom full-width (96% W × 50% H)
Camera: [...]
Scene: [...]
Character: [...]
Pose: [one frozen state]

Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of the bottom panel)
Camera: [...]
Scene: [...]
```

**Page rhythm:**  
[quiet → explosive → quiet]  
or  
[wide → close → wide]  
or  
[setup → escalation → punchline]

**Panel hierarchy:**  
Make [panel] largest because it contains the decisive story beat.

**Continuity across panels (planning note):**  
Keep character design, wardrobe state (per panel), environment, and visual style consistent; repeat each panel's current state in full inside that panel rather than writing model-addressed instructions.

**Important:**  
Each panel depicts one timestamp. Do not place multiple sequential copies of the same character inside one panel unless the requested visual language deliberately uses motion-afterimage conventions.

---

# TEMPLATE 20 — REFERENCE-IMAGE CONTINUATION

## USE WHEN

A prior image is already close to correct and the user wants the next beat.

Usually better than rebuilding the subject from scratch.

## TEMPLATE (v2 output grammar)

`Style:` comes first; the reference-image directive and PRESERVE / CHANGE lines follow; then the standard `Camera:` → `Scene:` → character blocks → `Location:` → `Atmosphere:` block. The fence stays self-contained even though the reference image carries identity.

```text
Style: [verbatim Style lock]
Use the supplied image as the primary continuity reference.
Preserve unchanged: facial identity, adult status, apparent age, hair shape/color, body proportions, visible outfit construction/colors, recurring accessories, environment architecture, palette, rendering style, general lighting direction.
Change only: [pose] [expression] [camera] [specific new object/event]
Camera: [camera only — no scene details]
Scene: [new frozen scene — visible environment, set pieces, background objects]
Character: [verbatim Permanent Identity, or shortened when the supplied reference image already locks identity, always keeping explicit adult status]
Clothes: [present-state clothing as visible geometry]
Hands: [...]
Expression: [facial expression], gaze [direction/target]
Dialogue: "[short line]" — optional
Pose: [new frozen state in full]
Location: [optional — only if distinct from Scene:]
Atmosphere: [...]
```

Planning note: do not redesign unrequested features; describe the next beat in full.

---

# TEMPLATE 21 — REFERENCE-IMAGE CORRECTION / EDIT

## USE WHEN

The image is mostly right but contains one or more errors.

## RULE

Separate **KEEP** from **CHANGE**, and keep the change dependency-limited: only the wrong detail and the fields that physically depend on it.

## TEMPLATE (v2 output grammar)

```text
Style: [verbatim Style lock]
Use the supplied image as the source.
Keep unchanged: [identity] [hair] [outfit] [environment] [composition elements that are correct]
Change: [wrong hand → corrected hand state] [head direction] [missing prop] [camera crop] [garment detail]
Final state: [corrected image described positively and literally]
Camera: [camera only — no scene details]
Scene: [visible environment, set pieces, background objects]
Character: [verbatim Permanent Identity, or shortened when the supplied reference image already locks identity, always keeping explicit adult status]
Clothes: [present-state clothing as visible geometry]
Hands: [...]
Expression: [facial expression], gaze [direction/target]
Dialogue: "[short line]" — optional
Pose: [...]
Location: [optional — only if distinct from Scene:]
Atmosphere: [...]
```

Do not merely say:
“fix the hand.”

Say:
“her right hand rests flat against the tabletop, all five fingers visible and naturally separated.”

---

# TEMPLATE 22 — SOURCE/CANON RECONSTRUCTION

## USE WHEN

The user wants a recognizable scene from an existing work.

## DIRECTOR PROCESS

Before generating:

1. Identify the exact scene.
2. Verify character appearance/outfit when possible.
3. Separate canonical facts from inferred reconstruction.
4. Rebuild the visual in literal language.
5. Avoid assuming the model knows what “that scene” looks like.

## TEMPLATE

**Style:**  
[canonical visual language or requested reinterpretation].

**Cinematic scene of:**  
[literal reconstruction of the moment].

**Character:**  
[verified visible design].

**Distinctive:**  
[scene-specific recognizable element].

**Pose / camera:**  
[reconstructed or newly directed framing].

**Scene:**  
[recognizable location pieces].

**Action state:**  
[the single selected instant].

If exact source information is uncertain, do not fabricate precision. Use the most defensible reconstruction.

---

# TEMPLATE 23 — STYLE VARIATION SET

## USE WHEN

The composition should remain constant while style changes.

## RULE

Freeze scene content.

Change only rendering language.

## BASE SCENE LOCK

Subject: [...]  
Pose: [...]  
Camera: [...]  
Environment: [...]  
Expression: [...]  
Object relationships: [...]

### STYLE A
[style block]

### STYLE B
[style block]

### STYLE C
[style block]

The underlying visual state remains identical.

This allows meaningful style comparison instead of generating three entirely different compositions.

---

# TEMPLATE 24 — CAMERA VARIATION SET

## USE WHEN

The user wants to explore cinematography without changing the event.

## RULE

Freeze subject state and alter only camera.

### VERSION A — WIDE
Shows geography.

### VERSION B — MEDIUM
Shows action + expression.

### VERSION C — CLOSE
Shows emotional detail.

Repeat all important character/outfit/state information in each prompt.

Do not write:
“same scene from closer.”

Write the complete new camera framing.

---

# TEMPLATE 25 — VISUAL DIRECTOR AUTO-SEQUENCE

## USE WHEN

The user's request is complex and no supplied image count makes obvious sense.

The agent should select the structure automatically.

## DIRECTOR OUTPUT

**RECOMMENDATION — I recommend [X] images because [reason].**

Then assign:

### IMAGE 1 — [BEAT NAME]
Purpose: [...]

### IMAGE 2 — [BEAT NAME]
Purpose: [...]

### IMAGE 3 — [BEAT NAME]
Purpose: [...]

Optional:
### COMBINED PAGE
Use when the sequence becomes stronger when viewed together.

Then produce every complete prompt.

Do not stop after recommending the structure.

---

# COMMON SEQUENCE ARCHETYPES

## ACTION
Anticipation → Peak → Aftermath

## REVEAL
Uncertainty → Reaction → Explanation

## COMEDY
Setup → Escalation → Punchline

## HORROR/SUSPENSE
Clue → Recognition → Reveal

## CHASE
Gap established → Obstacle → Escalation

## TRANSFORMATION
Before → Stable midpoint → Final

## CONFRONTATION
Standoff → Decisive action → Result

## DISCOVERY
Approach → Detail insert → Reaction

## COSTUME / OUTFIT SERIES
Establish character → Outfit A → Outfit B → Outfit C

Keep the identity/camera logic consistent enough that changes remain readable.

---

# HOW THE AGENT SHOULD CHOOSE CAMERA SHOTS

## WIDE
Use for:
- geography
- group blocking
- confrontations
- environment
- chase relationships

## MEDIUM
Use for:
- physical interaction
- dialogue
- action + expression
- object handling

## CLOSE-UP
Use for:
- facial reaction
- emotional pivot
- important object

## EXTREME CLOSE-UP / INSERT
Use only for:
- a decisive small detail

## LOW ANGLE
Useful for:
- foreground reveals
- scale
- dominance
- fallen-object perspective

## HIGH ANGLE
Useful for:
- vulnerability
- spatial geometry
- floor layouts

## OVER-THE-SHOULDER
Useful for:
- confrontation
- POV information
- conversations
- reveals

Do not choose unusual angles merely to make the prompt sound cinematic.

---

# ACTION-SEQUENCE CAMERA PROGRESSION

A useful default is:

**SETUP — wider and calmer**

↓  

**PEAK — closer or more dynamic**

↓  

**AFTERMATH — wider, lower, or quieter**

Example:

Image 1: medium-wide, eye level  
Image 2: medium dynamic three-quarter angle  
Image 3: low-angle reveal through foreground

This creates visual pacing without changing the subject randomly.

---

# DISTINCTIVE FIELD RULE

`Distinctive:` should contain the visual thesis.

Good:

**Distinctive:** one brass bullet suspended at cheek height, separated from her face by only a few centimeters.

Good:

**Distinctive:** the fallen man's shoulder fills the lower foreground while her widened eyes remain visible beyond him.

Weak:

**Distinctive:** dramatic action.

Weak:

**Distinctive:** beautiful woman.

If `Distinctive:` cannot be made concrete, the scene may not yet have a strong visual idea.

---

# HANDS RULE

Hands cause disproportionate scene confusion because they interact with objects.

Whenever hands matter, specify:

- left/right
- visible/not visible
- open/closed/gripping
- object
- contact point
- location relative to torso

Example:

**Hands:** left palm flat against the wall at shoulder height; right hand behind her lower back gripping the metal railing.

Better than:

“one hand on the wall.”

---

# CLOTHING STATE RULE

Clothing descriptions should describe the current visible geometry.

Use:

“jacket open, both front panels hanging beside the torso”

rather than:

“she opened her jacket”

Use:

“sleeves rolled to the elbows”

rather than:

“she rolls up her sleeves”

Use:

“hood resting flat against her upper back”

rather than:

“hood down”

The same principle applies to damaged, displaced or partially changed clothing.

---

# PHYSICAL CONTACT RULE

Whenever two subjects touch, state:

WHOSE
+
WHAT BODY PART/OBJECT
+
CONTACTS
+
WHAT LOCATION

Example:

“his left palm against her right shoulder”

“her right boot planted on the overturned chair seat”

“the metal cuff encircling her left wrist connected by a short chain to the right cuff”

Avoid vague descriptions such as:

“he grabs her”

“they struggle”

“she is restrained”

unless immediately converted into a visible contact state.

---

# MOTION RULE

A still image can imply motion without describing chronology.

Use:

- body lean
- airborne hair
- suspended debris
- cloth displacement
- motion streaks
- environmental reaction
- directional perspective

Do not describe multiple phases of movement.

Example:

Weak:
“she spins around and points the gun.”

Better:
“torso twisted clockwise, coat hem extended horizontally behind her, right arm fully extended toward camera with pistol aligned along her gaze.”

---

# ATMOSPHERE RULE

Atmosphere means:

- light
- haze
- smoke
- rain
- snow
- dust
- fog
- color temperature
- airborne particles

It does not replace the actual environment.

Weak:

“dark scary atmosphere”

Better:

“cold blue overhead fluorescent light, weak amber doorway spill, thin dust suspended in the beam”

---

# DIALOGUE RULE

Dialogue is optional.

Prefer the image to make sense without it.

Use dialogue when:

- the line itself is iconic
- the joke requires wording
- the user explicitly wants comic dialogue

If typography reliability matters, consider generating the image without text and adding lettering afterward.

---

# CONSTRAINT RULE

Only add constraints for predictable failures.

Useful:

- one character only
- keep both feet inside frame
- preserve the supplied outfit
- no additional weapons
- no dialogue text
- non-graphic injury

Usually unhelpful:

long walls of unrelated negatives.

Always describe the desired state first.

---

# FINAL TEMPLATE QUALITY CHECK

Before releasing any prompt, ask:

1. What single instant does this image depict?
2. What should the viewer notice first?
3. Is style established early?
4. Does each character have localized attributes?
5. Are only visible clothes described?
6. Are hand/object contacts explicit?
7. Is the body pose photographable?
8. Is camera position understandable?
9. Can foreground, midground and background be mapped?
10. Do gaze and action vectors make sense?
11. Did narrative verbs sneak in where state descriptions would be clearer?
12. Does this actually need another image?
13. If multiple images exist, is continuity repeated rather than implied?
14. Are constraints limited to probable failures?
15. Could Grok draw this without having to invent the scene's basic geometry?

If the answer to #15 is no, rewrite it before presenting it.