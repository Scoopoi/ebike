# Battery box: how you get in, and how rain stays out

Status: design, **not in the DXF yet**. The box is cut when the Makita adapters arrive; then `make_box.py` gets these changes.
Box coordinates: x from the rear (0–310), y across (0 = centre line, + = right side), z up from the floor.

## 1. Getting in (no tools)
- **Lid on a hinge, 2 latches.** Stainless piano hinge (1.5 x 25 mm, 250 mm long) riveted along the **left** long edge,
  outside. 2 TK4001-2 latches on the **right** wall at x 110 and x 200: body on the wall, keeper on the lid top
  (it is a 90° latch, made for lids). The 6 lid screws and the 6 lid brackets go away.
  Why sideways: the saddle sits 2 cm in front of the box, so a lid hinged at the rear or front would hit it.
- **Battery tray lifts out.** The 4 Makita adapters bolt to a flat 1.5 mm aluminium tray (230 x 160).
  Open the lid → unplug the tray plug (XT60) → lift the tray out by 2 webbing straps → slide the batteries off outside.
  (There is no room to slide a battery off inside the box, the 2 rows touch end to end.)
- **Wires never move.** Each blue adapter is bolted to the tray upside down (its flat top face on the tray), so the battery
  sits on top of it, upside down. That's fine for Li-ion. The adapter wires stay on the tray: the 2S2P wiring (series + parallel)
  is done on the tray, with **one XT60 plug** out to the controller. To take a battery off, you only slide the battery off its
  adapter. The adapter and its wires stay where they are.
- Use the TK4001-2 **with keyhole** for the lid and the 4 box-to-rack latches: a small padlock stops theft.

## 2. Keeping rain out
| Where | Fix |
|---|---|
| Lid edge | Lid gets a **15 mm skirt bent down** on both long sides = drip edge, it overlaps the wall top outside by 15 mm. Rain runs off outside the box |
| Wall tops | Side, front and rear walls get an **8 mm flange bent inwards** at the top. Self-adhesive **EPDM D-profile 9 x 5 mm** on the flange. The lid presses on it |
| Corners of the flange | Fill with Sikaflex / PU sealant |
| Riveted seams (front/rear wall flanges) | Sealant in the joint before riveting. Use **closed-end (sealed) pop rivets** 3.2 mm |
| Heatsink window (front wall) | Thin silicone gasket or a bead of silicone between heatsink and wall, screws with sealant |
| Top panel (printed) | 2 mm foam gasket under its flange. Missile switches have covers; seal the LDR dome and status LED with clear epoxy |
| Light pods | Rubber grommet in the 8 mm wire hole, silicone under the pod |
| Tail light slot | Diffuser plug glued in with clear silicone |
| Cable out (motor + bike plug) | **M20 cable gland** in the front wall, low. Cable makes a **drip loop** (goes down below the gland before it goes up) |
| Floor | Rubber feet seal their own 8 mm holes. **2x 5 mm drain holes** at the rear corners of the floor (water that gets in runs out) |
| Vent | **M12 breather plug (IP68 membrane)** high in the rear wall: stops condensation and pressure pumping when it warms up/cools down |
| Plugs outside the box | XT60 (motor) and GX16 (bike): dielectric grease, and a rubber cap/boot when unplugged. Better: swap to Julet waterproof e-bike plugs later |
| Electronics | Conformal coating spray on the controller board. ESP32 under the plastic top panel, so Bluetooth gets out of the aluminium box |
| Under the box | Splash tray + **rubber flap** at the rack end (the old design had the flap, the new parts list lost it) |

Rain from above: the skirt does the work. The gasket stops spray and the drain lets out what still gets in.
It will be splash-proof (like IPX4), not something you can put under water.

## 3. What changed in the box DXF (when it is cut)
- box_body: 8 mm inward top flanges on both side walls (straight part, x 15–290), 2 drain holes, latch holes on the right wall
  (drill from the real latch), hinge rivet holes on the left wall. No battery dock holes (they go in the tray).
- box_front / box_rear: 8 mm inward top flange. Rear: M12 vent hole. Front: gland stays.
- box_lid: 15 mm skirts down on both long sides, keeper holes for 2 latches, hinge rivet holes. No screw holes.
- New battery_tray (230 x 160, no holes, drill the adapters by hand). lid_bracket x6 removed.
- Width with latches: about 230 mm (latch bodies stick out ~17 mm on the right). Check the locker.

## 4. Missing compared with the old design (the old 3D page) and normal e-bikes
| What | Old design / normal e-bike | Now | Fix |
|---|---|---|---|
| Rubber flap at the rack end | yes | gone | add a 60 x 100 rubber flap under the rack end (old inner tube) |
| Bluetooth through the box | plastic (ASA) shell | aluminium box blocks it | ESP32 antenna under the plastic top panel |
| Box lock | – | latches only | keyhole latches + padlock |
| Easy battery access | lid screws | 6 screws | hinge + 2 latches + lift-out tray |
| Reflectors (Danish law) | normal bike has them | – | check: white front, red rear, yellow pedal and wheel reflectors are still on the bike |
| Walk assist (6 km/h) | most e-bikes | code has a `walking` flag but never uses it | optional: hold a button = 6 km/h push help (legal) |
| Back-pedal = no help | most e-bikes | PAS gives help both ways | optional: 2nd hall sensor for direction |
| Battery temperature | Makita tools read it | not read | optional: read the Makita thermistor pin on one pack |
| Waterproof plugs | Julet/Higo | XT60 + GX16 | grease + caps now, Julet later |
