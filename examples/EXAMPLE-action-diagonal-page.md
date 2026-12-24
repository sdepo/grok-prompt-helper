# Example — 6-Panel Diagonal + Inset Action Page (v2.4.5)

**Framework Version:** v2.4.5 · **Project Version:** v0.1 (example)
**Purpose:** demonstrate the plain-language `M4-DIAGONAL` / `M5-KINETIC` layout with `slanted-cut`, `border-break`, and `overlapping-inset`,
page-level shared `Style:` / `Scene:` / `Atmosphere:`, a panel-scoped speed-line `Atmosphere:` override, and an intentional mid-air leap
with no support under it. Text example only; not yet generated in Grok Imagine.
**Layout note (outside the fence):** this test page deliberately combines three layout features. The mode file caps modifiers at 1 on 6–7 panel pages,
so watch whether the gutters hold in the live render.

**Manuscript excerpt (source for the `Beats:` quotes):**

> On a rain-soaked rooftop at night, adult courier Ren squares off against adult enforcer Voss. Ren sprints across the wet concrete. Ren leaps over Voss's swing. Voss shouts, "You're too slow!" Ren's boot slams into Voss's guard. Voss staggers back, eyes wide.

Both characters are adults. Step 0 cast locks:

```
Character: Ren, woman in her mid-20s, short tousled auburn hair, amber eyes, lean athletic adult build
Character: Voss, man in his late 30s, buzz-cut black hair, scar across the left eyebrow, heavy muscular adult build
```

**Panel IDs (planning only, never printed in the fence):** P01-A top establisher · P01-B slanted left sprint · P01-C slanted right mid-air leap ·
P01-D lower-left guard · P01-E lower-right dominant impact + border-break · P01-F tiny overlapping inset (Voss's eye).

---

## Copy-ready fence

Pre-Fence Evidence Header (outside the fence, printed first):

```text
Mode: Multi-Panel | Panels: 6/6 (6 distinct Camera: blocks)
Beats: P1 "squares off against adult enforcer Voss" → both face off across the rooftop · P2 "Ren sprints across the wet concrete" → Ren mid-stride · P3 "Ren leaps over Voss's swing" → Ren airborne over the swing · P4 "Voss shouts" → Voss braces, mouth open · P5 "Ren's boot slams into Voss's guard" → boot against crossed forearms · P6 "Voss staggers back, eyes wide" → Voss's eye close-up
Shots: P1 eye-level wide shot, 24mm, framed from heads to boots · P2 low-angle side-tracking medium-wide shot, 28mm, framed from head to boots · P3 moderate low-angle medium shot, 24mm, framed full body against the sky · P4 eye-level over-the-shoulder medium shot from behind Ren, 50mm, framed from heads to waists · P5 dynamic low-angle close shot from the side, 35mm, framed from shoulders to knees · P6 extreme close-up, 85mm, tight crop on Voss's left eye
Omitted (crop/angle/occlusion): P4 Ren's face (back of head, over-the-shoulder); P6 Voss's jacket body (crop) | Scales: Voss's forearm guard = forearm length
```

```text
Style: clean manga linework, black ink, screentone shading, high-contrast night palette with cold blue-gray tones
Scene: flat concrete rooftop, rain-slick surface with shallow puddles, low parapet wall along the back edge, dark city skyline with lit windows beyond
Atmosphere: heavy rain streaks, cold blue night light, wet reflections on the concrete
Portrait page, 6 panels including 1 tiny overlapping inset | Reading order: left-to-right | clean white gutters, thick black borders, no blending between panels | top tier: one wide establishing panel | middle tier: two slanted wedge panels divided by a diagonal white cut running from upper left to lower right | bottom tier: narrow left panel and dominant right impact panel | tiny overlapping inset on the lower-right corner of the impact panel

Top tier, wide panel:
Camera: eye-level wide shot, 24mm, framed from heads to boots
Character: Ren, woman in her mid-20s, short tousled auburn hair, amber eyes, lean athletic adult build
Clothes: charcoal hooded jacket zipped halfway, hood down, black fitted pants, white high-top sneakers
Hands: both hands loose at her sides, fingers slightly curled
Expression: brows lowered, eyes narrowed and steady, lips pressed, gaze straight across at Voss
Pose: standing on the left third of the rooftop, torso angled three-quarters toward the right, knees slightly bent, weight on the balls of her feet
Character: Voss, man in his late 30s, buzz-cut black hair, scar across the left eyebrow, heavy muscular adult build
Clothes: dark olive tactical jacket, black cargo pants, black combat boots
Hands: both hands open, raised in front of his chest, palms facing Ren
Expression: brows drawn down, eyes narrowed, mouth set in a flat line, gaze fixed on Ren
Pose: standing on the right third of the rooftop, torso squared toward the left, feet planted wide apart

Middle tier, slanted left:
Camera: low-angle side-tracking medium-wide shot, 28mm, framed from head to boots
Character: Ren, woman in her mid-20s, short tousled auburn hair, amber eyes, lean athletic adult build
Clothes: charcoal hooded jacket zipped halfway, hood down, black fitted pants, white high-top sneakers
Hands: both hands clenched into fists, left arm swung forward, right arm swung back
Expression: brows pulled down hard, eyes wide and focused, teeth clenched, gaze forward to the right
Pose: running toward the right in mid-stride, torso leaning forward, left leg extended ahead, right leg pushing off the wet concrete behind, jacket hem trailing back

Middle tier, slanted right:
Camera: moderate low-angle medium shot, 24mm, framed full body against the sky
Character: Voss, man in his late 30s, buzz-cut black hair, scar across the left eyebrow, heavy muscular adult build
Clothes: dark olive tactical jacket, black cargo pants, black combat boots
Hands: right hand open, right arm swung across in front of his body at waist height; left hand clenched near his hip
Pose: crouched low in the lower left of the frame, torso twisted toward the right, knees deeply bent, right arm extended in a horizontal swing below the airborne figure
Character: Ren, woman in her mid-20s, short tousled auburn hair, amber eyes, lean athletic adult build
Clothes: charcoal hooded jacket zipped halfway, hood down, black fitted pants, white high-top sneakers
Hands: both hands clenched into fists, arms tucked close to her sides
Expression: brows lowered, eyes narrowed, mouth open in a shout, gaze down toward Voss
Pose: airborne in the upper center of the frame above Voss's swinging arm, body fully off the ground, torso tilted forward, knees drawn up toward her chest, feet clear of Voss's arm

Lower tier, narrow left:
Camera: eye-level over-the-shoulder medium shot from behind Ren, 50mm, framed from heads to waists
Character: Voss, man in his late 30s, buzz-cut black hair, scar across the left eyebrow, heavy muscular adult build
Clothes: dark olive tactical jacket
Hands: both forearms crossed in front of his chest, hands open with fingers spread
Expression: brows raised and pinched together, eyes wide, mouth open shouting, gaze toward Ren in the foreground
Dialogue: "You're too slow!" — tail to Voss, upper left, clear of faces
Pose: standing center frame facing the camera, torso leaning back slightly, shoulders hunched behind his crossed forearms

Lower tier, dominant right impact panel, boot breaking the top border into the white gutter:
Camera: dynamic low-angle close shot from the side, 35mm, framed from shoulders to knees
Character: Ren, woman in her mid-20s, short tousled auburn hair, amber eyes, lean athletic adult build
Clothes: charcoal hooded jacket zipped halfway, black fitted pants, white high-top sneakers
Hands: both hands clenched into fists, left arm pulled back, right arm extended forward for balance
Expression: brows pulled down hard, eyes narrowed, teeth bared, gaze on Voss's crossed forearms
Pose: left side of the frame, body angled toward the right, right leg fully extended in a forward kick, right sneaker pressed against Voss's crossed forearms, left leg bent beneath her
Character: Voss, man in his late 30s, buzz-cut black hair, scar across the left eyebrow, heavy muscular adult build
Clothes: dark olive tactical jacket
Hands: both forearms crossed in an X in front of his chest, hands clenched into fists, the right sneaker pressed against the crossed forearms
Expression: brows drawn together, eyes squeezed shut, teeth gritted, head turned slightly aside
Pose: right side of the frame, torso arched backward from the kick, shoulders driven back, feet sliding on the wet concrete
Atmosphere: black-and-white radial impact burst exploding outward from the sneaker and crossed forearms, heavy rain streaks, cold blue night light

Tiny overlapping lower-right inset:
Camera: extreme close-up, 85mm, tight crop on Voss's left eye
Scene: plain white background with short black radial lines around the eye
Character: Voss, man in his late 30s, buzz-cut black hair, scar across the left eyebrow, heavy muscular adult build
Clothes: bare skin around the eye, rain droplets on the brow
Expression: eye wide open, pupil small, brow pulled up, rain droplets on the lashes, gaze toward the left
```

## Outside-fence notes

- `[Assumed — confirm]` Ren's jacket is charcoal and Voss's jacket is dark olive (colors not specified in the manuscript).
- `[Suggested dialogue — revise/drop?]` "You're too slow!" for Voss (manuscript says he shouts, but gives no line).
- Delivery: Grok Imagine Quality mode (Image 2.0), 2:3 (Poster).
