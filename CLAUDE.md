# E-bike kit (Scoopi)

A removable friction-drive e-bike kit for Scoopi's Centurion bike, plus a tracking app.
The root of this repo is the phone app (PWA, live on GitHub Pages). Everything for the kit is in `kit/`.

## How to talk to Scoopi
- Short answers, simple words, short sentences.
- He writes Danish or English. Answer in the language he writes in.
- He is a skilled smith with access to a metal shop (laser, bending, welding, CNC). Has 3D printer, ESP32 experience.
- Phone: Samsung Galaxy A54 in a rugged ring case. Lives in Hvidovre, Denmark.

## The kit in one paragraph
MY1016 36 V brushed motor on a steel rack over the rear wheel. The motor drives a 125 mm PU roller by belt
(motor's own 22T HTD3M pulley, 48T on the roller, 366 mm belt, 15 mm wide pulley, 10 mm belt). The roller sits on a
swing arm that turns around the motor shaft, pulled onto the tyre by a ~250 N spring. A park lever lifts it off.
4 Makita 18 V batteries (2S2P = 36 V) in a 1.5 mm aluminium box that clicks off the rack with 4 TK4001-2 latches.
The rack comes off the bike with 4 quick pins; struts fold flat for a school locker.
Controller: ESP32 (classic WROOM-32) + IRFB4110 low-side switch + MBR40100FCT diode + TC4420 driver + INA181A2 with 2 mOhm shunt.
Pedal assist only (Danish pedelec rules: 250 W, 25 km/h). Turbo is for private land. Brakes cut power through reed switches
(hardware cut via diodes on the TC4420 input). Rider 90 kg.

## Folders
- `kit/dxf/` laser parts. `make_dxf.py` (steel + heatsink), `make_box.py` (1.5 mm alu box), `make_sheets.py` (nests one DXF per material
  into `sheets/`), `check_dxf.py` (checks overlap, hole size vs thickness, web, distance to bend lines). Run all 4 after any change.
  `make_cut_now.py` -> `cut_now/` = only the parts that are safe to cut (nothing that waits on a measurement). `cut_now/CUT_LIST.md` lists cut vs wait.
  Layers: CUT, BEND (not cut), INFO (names). Units mm.
  Materials: 4 mm steel (S235), 1.5 mm aluminium 5754 (inside radius 1.5, K 0.4), 5 mm aluminium (heatsink, holes 2.5 laser, tap M3 by hand,
  Scoopi chose this on purpose, so check_dxf warns on it).
- `kit/box_prints/` 3D prints for the box (top panel, light pods, tail diffuser). `make_box_prints.py` (manifold3d).
- `kit/phone_mount/` phone mount STL + `make_mount.py`.
- `kit/esp32/` Arduino code. `kit/wiring/` wiring diagram. `kit/nfc/` NFC tag texts.
- `kit/model/` 3D pages (three.js). `template.html` -> `build.py` -> `ebike-kit.html` (3D model + bump/wheelie tests).
  `make_guide.py` -> `samleguide.html` (Danish step-by-step assembly guide). Sims: `sim.py`, `wheelie.py`, `phone_sim.py`.
  In the model 1 unit = 100 mm, box x from the rear = (x + 2.0) * 100.
- `kit/tools/build_gallery.py` -> `kit/model/parts3d.html` (all parts in 3D).
- `kit/README.md` build notes, `kit/BOLTS.md` fasteners, `SHOPPING.md` parts with AliExpress links.

## Key numbers (keep these in sync across DXF, prints and the 3D model)
- Box outside 310 x 170, 115 high. Rear 100 with a 15 mm 45 deg chamfer, front 20 mm 45 deg chamfer. Batteries + docks 95 mm tall.
- Lid screws at x 110/190/270 from the rear, 73.15 mm from the centre line (over the M4 rivnut in lid_bracket).
- Top panel 122 x 97, plug 95 x 71, lid window 96 x 72, screws at +-55 / +-42.5, centre 225 mm from the rear.
- Heatsink 80 x 60, holes at +-34 / +-24 from its centre; front wall window 56 x 36.
- Light pods: M4 at 250 and 290 mm from the rear, 8 mm wire hole at 270, 54 mm up. Tail light slot 140 x 10, M3 at +-77.
- Belt centre distance 129.9 mm (swing arm slot 129.8 +-4).
- Motor (measured 2026-12-09): boss 32 mm, plate holes 86 x 80 centre to centre. Pivot bushing 40 OD / 32.1 ID / 14 long.
- 2-part arm (2026-12-09): arm_inner on the bushing, swing_arm 41 mm out (outside the motor pulley), 2 M6 spacers 28 mm behind the pivot. See kit/ARM_ASSEMBLY.md.

## Open questions (ask Scoopi before deciding)
- Makita adapter hole pattern (AliExpress part not arrived). Floor slots give +-6 mm.
- How far a Makita battery must slide before it lifts off. The 2 battery rows touch end to end, so there may be no room. May need a new layout.
- Test swing_arm, arm_inner, park_lever and park_link in PLA (`make_pla_test.py` -> `dxf/pla_test/`) on the bike first (spring anchor and park pivot moved 18 mm on 2026-12-09).
- Spring + park lever do not work as drawn (2026-12-11 check, see kit/ARM_ASSEMBLY.md): hanger spring anchor gives the roller only
  0.27-0.46x the spring force and is only 55 mm long; lever 22 + link 55 = 77 mm can't reach the parked arm hole (83.6 mm). Needs a redesign.
- Rack: cross tubes at 0/60/215/360 mm from the rail rear end (never 230-350: roller). Motor hanger hangs on a 20x2 "motor spine" tube
  (its rear edge is 5 mm short of the front cross tube). 12 V supply must give 3 A (XL7015 is 0.8 A).

## Rules
- Never weaken safety: brake cut, fuse rated >= 58 V DC (now a 30 A 1000 V PV fuse), TO-220 insulation kit on the MOSFET.
- Makita packs don't stop themselves when empty: controller cuts at 32 V (16 V per pack). Always 4 packs with the same charge.
- Light pods: 22 ohm 3 W resistor, so the code runs them at PWM 150/255. Don't raise it without a bigger resistor.
- After changing a shared number, update DXF, prints and the 3D model together, then run `check_dxf.py` and look at the 3D model.
