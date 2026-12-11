# Cut list – what to laser today

Units mm. Layer `CUT` = cut. Layer `BEND` = bend line, do NOT cut (only on the splash tray). No text in these files.
Made by `make_cut_now.py` from `make_dxf.py`. Checked with `check_dxf.py`.

## Safe to cut now
| File | Material | Part | Qty | Note |
|---|---|---|---|---|
| `cut_now_4mm_steel.dxf` | 4 mm steel S235 | bike_tab | 4 | M5 slot + 6 mm hole for the quick pin |
| `cut_now_4mm_steel.dxf` | 4 mm steel S235 | strut_eye | 12 | 8 on strut ends, 4 as hinge lugs on the rails |
| `cut_now_4mm_steel.dxf` | 4 mm steel S235 | motor_hanger | 1 | 110 x 135 (narrow so the roller clears it by ~8 mm). Motor holes 86 x 80 centre to centre, 6.6 mm. Boss hole 33 mm. **Print `motor_hanger_1to1.pdf` at 100 % and hold it on the motor plate first.** It does not reach the rack by itself: weld it to the 20x2 motor spine tube (README, rack) |
| `cut_now_4mm_steel.dxf` | 4 mm steel S235 | latch_plate | 4 | TK4001-2 keeper holes 2x 4 mm, 17 mm apart (from the seller drawing) |
| `cut_now_5mm_aluminium.dxf` | 5 mm aluminium | heatsink | 1 | 7 holes 2.5 mm, tap M3 by hand. The check warns about this on purpose |
| `cut_now_1_5mm_aluminium_5754.dxf` | 1.5 mm aluminium 5754 | splash_tray | 1 | Bend the 10 mm lip down 90°. Its holes sit under the cross tubes at 60 and 215 mm from the rail rear end (README, rack). Drill the rivnut holes in the tubes when you fit it |

## Wait – do NOT cut yet
| Part | Material | Qty | Waiting for |
|---|---|---|---|
| swing_arm | 4 mm steel | 1 | Spring + park geometry does not work yet (see ARM_ASSEMBLY.md, 2026-12-11). Then PLA test (`pla_test/swing_arm.stl`). Outer arm plate, see `kit/ARM_ASSEMBLY.md` |
| arm_inner | 4 mm steel | 1 | PLA test first (`pla_test/arm_inner.stl`). Turns on the 40 mm bushing. Countersink the 2 small holes 90° to Ø12.5 on the hanger side |
| park_lever | 4 mm steel | 1 | Redesign: lever + link are too short to lift the roller (77 mm reach, 83.6 needed) |
| park_link | 4 mm steel | 1 | Redesign together with park_lever |
| box_body, box_front, box_rear, box_lid | 1.5 mm aluminium 5754 | 1 each | The Makita adapters (hole pattern) and the slide-out test. The box layout may change |
| lid_bracket | 1.5 mm aluminium 5754 | 6 | Same as the box |

When a part is measured or tested: change the number in `make_dxf.py` / `make_box.py`, run all the scripts plus
`check_dxf.py`, then add the part to `SETS` in `make_cut_now.py`.
