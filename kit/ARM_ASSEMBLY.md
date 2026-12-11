# Swing arm – how it goes together (2-part arm)

Why 2 parts: the roller sits in the same plane as the motor plate (on the tyre centre), and the motor pulley
sits in front of the motor plate. So the plate that holds the roller must be outside the pulley, about 41 mm out.
A bushing that long would cover the pulley and block the belt. So:

- **arm_inner** (small plate) turns on a short bushing around the motor boss.
- **swing_arm** (outer plate) holds the roller axle, the spring hook and the park link.
- **2 spacer bolts** join them *behind* the pivot, on the side away from the roller. The belt goes between them and the roller.

Print `dxf/pla_test/*.stl` first (4 mm, PLA) and test everything on the bike before cutting steel.

## ⚠ Spring and park lever do not work as drawn (check 2026-12-11)
Numbers from the 3D model (motor centre = 0, roller 129.8 mm behind and 16.8 mm below it), checked with a small script:
- **Spring:** the hanger anchor is only ~59 mm from the pivot, the roller is 125 mm out. So the roller gets only
  0.46x the spring force (anchor at the rear hole) or 0.27x (front hole). For the 250 N roller force the bump test uses,
  the spring must pull **~550 N** (rear) or ~910 N (front). And hook to anchor is only **55 mm**: an extension spring that
  strong is longer than 55 mm with its hooks, so it can't be fitted.
- **Park lever:** lever hole (22 mm) + link (55 mm) reach 77 mm. With the pivot on the rear hanger hole, the arm hole is
  76.7 mm away when riding and **83.6 mm when parked** (15 mm lift). The link is too short to lift the roller.
  On the front hanger hole it is 136 mm away: no chance.
- So the PLA test will fail. Do not cut swing_arm, park_lever or park_link in steel. The motor_hanger plate is fine:
  unused holes do no harm, and new holes can be drilled by hand.
- Fix idea (not drawn yet, needs Scoopi's OK): a **compression spring on a guide rod** from a tab on the rack down to the arm
  ~115 mm out (that is how the old 3D model drew it: ratio ~0.9, so a ~280 N spring), and a park lever that lifts the arm at
  the same point (cam or over-centre link sized from the real spring position).

## Side view (z = distance out from the motor plate face, mm, numbers from the 3D model)
```
 z  0– 4   motor_hanger (bolted to the motor plate, 4x M6)
 z  4–18   pivot bushing (OD 40, ID 32.1, 14 long), welded to the hanger, around the Ø32 motor boss
 z  8– 9   thrust washer 40.5 x 50 x 1 (OD max 50, so it stays inside the countersunk heads)
 z  9–13   arm_inner, turns on the bushing (spacer screws countersunk, flush on the hanger side)
 z 13–14   thrust washer 40.5 x 1
 z ~14.5   DIN 471 circlip 40 (groove: Ø37.5, 1.85 wide, 10.2 mm from the hanger face)
 z 22–38   motor pulley 22T (on the motor shaft)          <- MEASURE where your pulley really is
 z 13–41   2 spacer tubes, 28 long (between arm_inner and swing_arm)
 z 41–45   swing_arm (outer plate)
```
**Measure before cutting spacers:** motor plate face → outer face of the motor pulley (or the shaft end, whichever is further).
Spacer length = that number + 3 mm − 13. With the model's 38 mm: 28 mm.

## Assembly order
1. Weld the bushing to the hanger, centred on the 33 mm hole (use a 32 mm bar through both as a jig). Keep the weld on the outside of the bushing, ≤ 4 mm high.
2. Bolt the hanger to the motor plate: 4x M6.
3. Countersink the 2 small holes in arm_inner (90°, Ø12.5) on the side that faces the hanger, and put the 2 M6x45 countersunk
   screws in from that side. Then slide on: thrust washer → arm_inner → thrust washer → circlip. It must turn freely with no play.
4. Fit the belt on the motor pulley.
5. Put the roller axle in swing_arm (see the stack below), with the 48T pulley on the roller and the belt over it.
6. Bolt swing_arm to arm_inner: the 2 countersunk screws already stick out of arm_inner, put on the spacer tubes, swing_arm,
   washer + nylock on the outside. (Only ~5 mm between the hanger and arm_inner, so no normal head or nut fits on that side.)
   The belt runs between the spacers and the roller.
7. Slide the roller axle in the slot to tension the belt (±4 mm), then tighten it.
8. Fit the spring and the park lever + link (stand-offs below), weld the hanger top to the front cross tube.
   Weld it so the roller is centred on the tyre.

## Roller axle stack (outside → in)
The M12 axle does NOT turn (it is clamped in the arm slot). The hub and the 48T pulley turn on the 2 bearings.
So nothing that turns may touch the axle or a spacer:

M12x90 **10.9** bolt head → washer → swing_arm slot → washer →
**outer spacer tube** (ID 12.2, OD 16, about 23 mm long: from the arm to the inner race of the outer 6201. Measure on the real hub) →
6201 inner race → inner-race spacer tube between the bearings → 6201 inner race → washer → M12 nylock.

48T pulley: **bore it out to 17 mm** so the outer spacer goes through it with 0.5 mm play all round.
Bolt it to the hub face with 4x M4 (drill the pulley, tap the hub). Centre it on the hub: a shallow pocket in the hub face
for the pulley boss, or 4 tight bolt holes. Check by hand that the pulley face runs true.
The spacer length also sets the belt line: the 48T teeth must line up with the 22T on the motor (model: z 22–38 mm).
The axle hangs out ~60 mm on one side: use 10.9, not 8.8.
Bolt length: washer 2.5 + arm 4 + washer 2.5 + spacer ~23 + hub ~35 + washer 2.5 + nylock 12 + 2 threads ≈ 85 mm, so **M12x90** (not 80). Check with the real hub.

## Hardware per joint
| Joint | Hardware | Qty |
|---|---|---|
| Motor plate ↔ hanger | M6x16 + nylock + 2 washers | 4 |
| Bushing ↔ hanger | weld (steel bushing, CNC turned: OD 40, ID 32.1, 14 long, circlip groove) | 1 |
| arm_inner on bushing | thrust washer 40.5 x 50 x 1 (or turned) + DIN 471 circlip 40 | 2 + 1 |
| arm_inner ↔ swing_arm | **M6x45 countersunk DIN 7991 (10.9)**, head flush in arm_inner (countersink 90° to Ø12.5 on the hanger side), spacer tube Ø10 x 28 (ID 6.5), washer + nylock on the outside of swing_arm | 2 |
| Roller axle | M12x90 10.9 + nylock + 2 washers + outer spacer ID 12.2 / OD 16, ~23 mm (on the bearing inner race, through the 48T bore) | 1 |
| 48T pulley ↔ roller hub | 4x M4x12 into tapped hub holes (drill 4 holes in the pulley, bore the pulley to 17 mm) | 4 |
| Spring ↔ hanger | M5x60 + stand-off tube ~36 mm + washer + nylock (brings the hook out to the arm plane) | 1 |
| Spring ↔ swing_arm | M5x20 + nylock (hole 70 mm from the pivot) | 1 |
| Park lever pivot on hanger | M6x60 + stand-off tube ~32 mm + 2 washers + nylock | 1 |
| Park link ↔ lever and ↔ swing_arm | M6x16 + nylock + washers (link on the outside) | 2 |
