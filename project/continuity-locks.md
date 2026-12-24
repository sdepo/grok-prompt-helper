# Continuity Locks — <Project Name>

**Framework Version:** v2.4.0-rc1 · **Project Version:** v0.1

> Track clothing state, prop transfers, and visible damage per Panel ID. Copy `project/` to `projects/<name>/` per story.

## 1. Clothing State per Panel (100% Static Visible Geometry)
Store complete garments with `front`/`back`/`both` visibility tags. At assembly, Rule 4 selects only items visible in that panel's `Camera:` crop—never use transition/process wording (`pulled down`, `being unzipped`).

| Panel ID | Character | Static `Clothes:` State (color + fabric/cut + geometry) | Visibility Tags | Removed / Unworn Props (moves to `Scene:`) |
| --- | --- | --- | --- | --- |
| P01-A | | | | |

## 2. Pre-Transfer Surfaces (transfer surfaces only)
When a later panel places a removed garment or prop onto a surface, mark that surface `"empty"` / `"bare"` in earlier panels.

| Surface | Empty in Panels | Receives Item in Panel | Item Descriptor |
| --- | --- | --- | --- |
| | | | |

## 3. Anchored Damage & Prop Scales
Size every prop or tear against a body/object landmark (`"2-inch seam split at left shoulder, rest of sleeve intact"`).

| Item / Garment | Anchored Scale & Intact Remainder | Applies from Panel |
| --- | --- | --- |
| | | |
