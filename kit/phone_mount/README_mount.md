# Phone mount (Galaxy A54 in Scoopi's rugged ring case)

Made for the case: 167 x 84 mm, ~14 mm at the edge, ring and camera slider sticking out ~4-5 mm.
- Side rails (7 mm + foam) hold the case by its edges, so the ring floats free.
- A pad under the camera slider holds the NFC tag right on your spot (137 mm from the case bottom).
- Top jaw slides, fits 155-180 mm long.
My numbers come from photos of a tape measure, so: if the phone sits loose, add thicker foam on the rails / tag pad.
If it does not fit at all, change RAIL / EDGE / PAD at the top of make_mount.py and run it.
To change the sizes, edit the numbers at the top of `make_mount.py` and run it.

## Print (PETG is best, it stands sun. PLA goes soft in a hot car/sun)
| Part | How to lay it | Notes |
|---|---|---|
| cradle.stl | back flat on the bed | 4 walls, 30-40 % infill, supports only "touching bed" for the lips |
| jaw.stl, jaw_back.stl | as exported | 4 walls, 50 % infill |
| clamp_top.stl, clamp_bottom.stl | as exported | 5 walls, 50 % infill |
| shim_22.stl / shim_25.stl | only if your bar is 22.2 or 25.4 mm | |

## Hardware
- 2x M5x16 button head + 2 nuts (cradle to clamp, nuts slide in under the platform)
- 2x M5x20 + 2 nuts (clamp around the bar, nuts in the traps on top)
- 2x M4x16 flat head + 2 nuts (pegs on the back for the rubber bands)
- 1x M4x12 screw (jaw_back to jaw, self-taps into the plastic)
- 2 strong hair ties or rubber bands
- 2 mm foam (EVA / neoprene) glued on the cradle face

## Assemble
1. Glue the NFC tag in the pocket on the pad (top of the cradle). 2 mm foam on the rails and 1-2 mm foam on the tag.
2. Jaw tongue through the slot, jaw_back on the back, M4 screw.
3. M4 flat heads from the front through the 2 side holes, nuts on the back = pegs.
4. Hair ties from the jaw_back hooks to the pegs. They pull the jaw down on the phone.
5. Clamp on the handlebar (measure it: 31.8 / 25.4 / 22.2 mm, use a shim if smaller).
   Turn the clamp on the bar to tilt the phone how you like, then tighten.
6. Bolt the cradle to the clamp platform.

Phone in: pull the top jaw up, put the phone in the bottom lip, let go.

## NFC with a case
Works through normal cases (plastic, silicone, leather). It does NOT work if the case has
a metal plate, a magnet ring, or bank cards in a wallet pocket between phone and tag.
