# Cut list – what to laser today

Units mm. Layer `CUT` = cut. Layer `BEND` = bend line, do NOT cut (only on the splash tray). No text in these files.
Made by `make_cut_now.py` from `make_dxf.py`. Checked with `check_dxf.py`.

## Safe to cut now
| File | Material | Part | Qty | Note |
|---|---|---|---|---|
| `cut_now_4mm_steel.dxf` | 4 mm steel S235 | bike_tab | 4 | M5 slot + 6 mm hole for the quick pin |
| `cut_now_4mm_steel.dxf` | 4 mm steel S235 | strut_eye | 12 | 8 on strut ends, 4 as hinge lugs on the rails |
| `cut_now_4mm_steel.dxf` | 4 mm steel S235 | latch_plate | 4 | TK4001-2 keeper holes 2x 4 mm, 17 mm apart (from the seller drawing) |
| `cut_now_5mm_aluminium.dxf` | 5 mm aluminium | heatsink | 1 | 7 holes 2.5 mm, tap M3 by hand. The check warns about this on purpose |
| `cut_now_1_5mm_aluminium_5754.dxf` | 1.5 mm aluminium 5754 | splash_tray | 1 | Bend the 10 mm lip down 90°. Drill the matching rivnut holes in the tubes when you fit it |

## Wait – do NOT cut yet
| Part | Material | Qty | Waiting for |
|---|---|---|---|
| motor_hanger | 4 mm steel | 1 | The motor: measure the bracket hole pattern and the boss Ø (`PIVOT_OD`) |
| swing_arm | 4 mm steel | 1 | PLA test on the bike first. The pivot hole also needs `PIVOT_OD` |
| park_lever | 4 mm steel | 1 | PLA test on the bike first |
| park_link | 4 mm steel | 1 | PLA test on the bike first (check the length) |
| box_body, box_front, box_rear, box_lid | 1.5 mm aluminium 5754 | 1 each | The Makita adapters (hole pattern) and the slide-out test. The box layout may change |
| lid_bracket | 1.5 mm aluminium 5754 | 6 | Same as the box |

When a part is measured or tested: change the number in `make_dxf.py` / `make_box.py`, run all the scripts plus
`check_dxf.py`, then add the part to `SETS` in `make_cut_now.py`.
