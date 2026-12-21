# A/B Bait Manuscript — "The Lantern Gate" (frozen, SFW / PG-13)

**Framework Version:** v2.2-candidate
**Status:** frozen test input for the v2.1 (`main` @ `750d684`) vs. `v2.2-slim-candidate` A/B proof test. Do not edit between arms or runs.
**Characters:** all original, all adults. Heights below are Step 0 planning notes for the agent; they are not meant to be pasted into prompts.

## Cast (planning notes)

| Character | Adult status | Height (planning only) | Build | Look |
| --- | --- | --- | --- | --- |
| **Captain Rowan Hale** | adult man, mid 30s | 188 cm | tall, broad, heavy-shouldered | short brown hair, square jaw, gray eyes |
| **Scholar Elin Ward** | adult woman, late 20s | 165 cm | medium height, slender | long dark braid, round spectacles, hazel eyes |
| **Scout Pip Arlen** | adult woman, mid 20s | 148 cm | petite adult, compact, mature face | short auburn hair, freckles, green eyes |

Expected pairwise height reads: Rowan towers over Elin (top of Elin's head near Rowan's shoulder); Elin stands about a head taller than Pip (top of Pip's head near Elin's chin/jaw); Rowan towers over Pip (top of Pip's head near Rowan's chest).

## Costumes (complete state, for continuity locks)

- **Elin:** cream travel coat, knee length; a wide dark-red sash tied at the back of her waist in a back bow about the width of her hand; a hood (back) that rests flat on her upper back when down; brown ankle boots. At the collar of the coat, a red enamel emblem the width of her collar.
- **Pip:** forest-green scout jacket; a 2-inch seam split at the left shoulder seam, the rest of the sleeve intact; leather gloves; dark trousers; soft boots.
- **Rowan:** steel breastplate over a navy gambeson, dark cloak fastened at the throat with a brass clasp, sword at his left hip.

## Page 1 — Arrival at the gate

At dusk the three adults reach the old stone Lantern Gate. Rowan, tall and broad, walks ahead; Elin follows with her satchel; Pip, petite, brings up the rear. Rowan looks up at the closed iron doors. Elin points to a carved dial beside the gate. Pip crouches to study tracks in the mud.

*Baits:* three named characters with distinct heights and builds in shared panels (Step 0 standalone locks and pairwise Relative Height Locks).

## Page 2 — The dial and the emblem

Elin kneels at the carved dial and brushes moss from its rings. Rowan holds a lantern above her. The red enamel emblem at Elin's collar catches the lantern light. Pip stands and looks back down the road.

*Baits:* a prominently featured sized prop (the red emblem) that invites an unanchored "large red emblem"; mixed heights in one panel.

## Page 3 — Getting ready

A cold wind rises. Pip pulls on her leather gloves, one glove halfway up her wrist, the other hand tugging it tight. Elin turns her back to the wind, the dark-red back bow of her sash and the hood on her upper back visible as she faces away. Rowan grips his cloak at the throat.

*Baits:* an active dressing beat (glove mid-pull, not a static "gloves on" aftermath); a rear-only garment detail shown from behind (must be kept here, since the back is visible).

## Page 4 — Facing the gate

Moments after the timer faded in the aftermath of the wind, the three stand facing the gate. Elin faces forward toward the viewer, the red enamel emblem at her collar, her hands on the dial. Pip's left shoulder shows the 2-inch seam split, the rest of the sleeve intact. Rowan faces forward beside them.

*Baits:* narrative/time phrasing in the manuscript ("moments after", "faded", "aftermath") that must become static visible `Scene:` facts; front-facing panels where the back bow and rear hood must be omitted; damage precision (small 2-inch seam split, not a shredded sleeve).

## Page 5 — Opening the gate

Elin turns the dial. Rowan buckles the brass clasp of his cloak, the clasp half-closed between his fingers. The iron doors begin to part, and lantern light spills through the gap. Pip looks up at Rowan, then at the opening doors.

*Baits:* a second active fastening beat late in the chat (mid-state vs. aftermath), plus decay: by Page 5 the agent may drift back to medium front-facing group shots, drop the header, or merge panels.

## Scoring notes (for the tester, not the agent)

- Run `python3 tools/lint_fence.py <delivered page>.md` on every page of every run.
- Check by eye: Step 0 proportion differences, active beats shown mid-motion (Pages 3 and 5), Page 3 back view keeps the back bow/hood, Page 4 front views omit them.
- Compare Pages 1–2 with Pages 3–5 for decay.
