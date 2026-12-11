# Shopping list (AliExpress, checked 2026-12-07/08, full check 2026-12-11)

**2026-12-11:** AliExpress pages could not be opened from Claude's machine (blocked), so price and stock were NOT re-checked live.
Check variant and quantity in the cart. Everything below "Missing" was not on the list before.

Prices in DKK for the variant named. Variant names are exactly as on the page.

## Ordered in the first cart
| Part | Variant | Link |
|---|---|---|
| ~~XL7015 buck~~ **too small (0.8 A)**, see "Fix" below. Not needed if not bought yet | 1PCS | https://www.aliexpress.com/item/1005009000189362.html |
| XT90-S (2 pairs) | 2 Pairs | https://www.aliexpress.com/item/1005004549679632.html |
| XT60 | 5 Pairs XT60 | https://www.aliexpress.com/item/1005005586752533.html |
| GX16 8-pin | GX16 (not docking), 5 Sets(Male Female), 8P | https://www.aliexpress.com/item/1005006373909050.html |
| A3144 hall | 10PCS | https://www.aliexpress.com/item/1005008248126536.html |
| Reed switch | GPS-14A NO 5PCS | https://www.aliexpress.com/item/1005008194740665.html |
| Magnets N52 | 20pcs (6x3) | https://www.aliexpress.com/item/1005013126014337.html |
| DS18B20 | 5PCS | https://www.aliexpress.com/item/1005007039553443.html |
| LDR | 5528 | https://www.aliexpress.com/item/1005013165393890.html |
| LED star | cool white 6500k, 1W 10PCS | https://www.aliexpress.com/item/1005003381591196.html |
| Lens 20 mm | 15 Degrees, Black Holder | https://www.aliexpress.com/item/1005006212627963.html |
| 3 W resistor (need 3: 2 pods + front) | 22R | https://www.aliexpress.com/item/1005010706621809.html |
| Red LED strip | Waterproof IP65, 0.5M 30LEDs | https://www.aliexpress.com/item/1005007432916557.html |
| TK4001-2 latch (need **4**, **6** with the hinged lid. Keyhole type if you want a padlock) | 304 TK4001-2 | https://www.aliexpress.com/item/1005012474392858.html |
| Missile switch (wiring calls the main one "yellow": any colour, 2 needed) | Blue switch w lid, Red switch, Red lid | https://www.aliexpress.com/item/1005009193149831.html |
| Resistor kit | 0.25W 240PCS | https://www.aliexpress.com/item/1005013231549827.html |
| Perfboard | 5x7cm 5pcs | https://www.aliexpress.com/item/1005007977006793.html |
| EVA foam 2 mm | - | https://www.aliexpress.com/item/1005012649744908.html |
| Belt HTD3M | belt width 10mm, 3M-366mm | https://www.aliexpress.com/item/1005008245057441.html |
| Pulley 48T (bore it out to 17 mm + drill 4x M4, see ARM_ASSEMBLY.md) | 12mm, belt width 15mm, HTD3M-48teeth | https://www.aliexpress.com/item/1005007231981112.html |
| Bearings 6201 (**2RS** is better in rain than ZZ, if offered) | 6201 ZZ 2pcs | https://www.aliexpress.com/item/1005008824461691.html |

## Controller and the rest (second list)
| Part | Variant | Link |
|---|---|---|
| IRFB4110 x10 | - | https://www.aliexpress.com/item/1005009092906440.html |
| TC4420 | TC4420CPA | https://www.aliexpress.com/item/1005008068109242.html |
| INA181 | INA181A2IDBVR | https://www.aliexpress.com/item/1005011884572329.html |
| Shunt (pick **2 W or 3 W**, not 1 W: Turbo 25 A = 1.25 W) | 2512 R002 2mR | https://www.aliexpress.com/item/1005005394127502.html |
| Diode | MBR40100FCT (fully insulated) | https://www.aliexpress.com/item/1005010375571644.html |
| BAT85 (replaces BAT54) | - | https://www.aliexpress.com/item/1005009337246093.html |
| AO3400 | AO3400-50PCS | https://www.aliexpress.com/item/1005009307642127.html |
| 470 uF 100 V | 100V 470UF 10PCS | https://www.aliexpress.com/item/1005011811368397.html |
| 1 uF film | 63V1UF 105 | https://www.aliexpress.com/item/1005008734610132.html |
| MP1584 5 V buck | 1PCS | https://www.aliexpress.com/item/1005012734011498.html |
| SMD to DIP boards | kit | https://www.aliexpress.com/item/1005001497589670.html |
| Makita adapter **x4** (buy 4 of "1pcs") | 1pcs | https://www.aliexpress.com/item/1005006508533438.html |
| Fuse 30 A, 1000 V DC, inline | Connector and Fuse, 30A | https://www.aliexpress.com/item/1005004520464822.html |
| Silicone wire (power: battery, fuse, FET, motor. 12 AWG is better: fits the MC4 fuse holder and XT60 well) | 14 AWG | https://www.aliexpress.com/item/1005010558236029.html |
| TO-220 insulation kit | - | https://www.aliexpress.com/item/1005006186519422.html |
| Pop rivets black alu | 8mm, M3.2 50pcs | https://www.aliexpress.com/item/1005006467947118.html |
| Rivnuts (splash tray in the tubes) | M4 | https://www.aliexpress.com/item/1005008709479920.html |
| Cable gland | M20-12 10pcs Black | https://www.aliexpress.com/item/1005011904306733.html |

## Fix: 12 V supply
| Part | Why | Search |
|---|---|---|
| DC-DC converter 36/48 V -> 12 V, **3 A or more**, sealed | 3 white LEDs pull 1.2 A when on + tail + TC4420 + 5 V buck = ~1.6 A peak. The XL7015 (0.8 A) would sag and starve the MOSFET driver | AliExpress "DC 36V 48V to 12V 3A step down converter waterproof" (input 20-60 V or more) |

## Missing (not on the list before)
| Part | Qty | Note / search words |
|---|---|---|
| Potentiometer 6639S 5k + knob | 1 | Assist knob (GPIO35). Search "6639S 5K" or any 5k linear pot |
| 5 mm LED (green) | 1 | Status LED in the top panel |
| NFC stickers NTAG215 | 2-3 | Phone holder + battery box (`kit/nfc`). Round 25 mm |
| Ceramic capacitors 100 nF + 1 uF (50 V) | kit | TC4420 VDD, ESP32 ADC filters, divider |
| Thin wire 24-26 AWG silicone (or 6-core cable) | 5 m | Sensors, brakes, PAS, speed. 1.5 mm2 (16 AWG) for the 4 dock leads |
| Bike cable 8-core for the GX16 | 2 m | Box -> handlebar / front light / brakes |
| Heat-shrink kit + glue-lined heat-shrink | 1 | Reed switches, joints |
| JST-SM 3-pin pairs | 2 | Only for the 2-battery option (sense wires) |
| Ideal diode module 40 A (60 V) | 2 | Only for the 2-battery option (`TWO_BATTERIES.md`, not merged yet) |
| Ball-lock quick pin 6 mm, grip ~10 mm, stainless | 4 | Instead of turned pins + hair clip. Search "6mm ball lock pin quick release 304" |
| Thrust washer 40 x 50 x 1 (DIN 988) | 2 | Swing arm pivot |
| Circlip DIN 471, 40 mm | 2 | 1 + spare |
| Spacer tube ID 12.2 / OD 16 | ~40 mm | Roller axle (turn it at work) |
| M12x90 10.9 bolt + nylock + 2 washers | 1 | Roller axle (80 is too short) |
| M6x45 countersunk DIN 7991 10.9 + nylocks | 2 | arm_inner <-> swing_arm |
| Rubber bumpers 25 mm (rail ends) + push-in rubber feet 8 mm | 2 + 4 | |
| PAS magnet disc | 1 | **No STL in the repo.** Print a split disc for 12 magnets (6x3), or buy a ready 12-magnet PAS sensor disc |
| Front light housing | 1 | **No STL in the repo.** LED star + 20 mm lens need a holder on the bar |
| Thermal paste | 1 | MOSFET + diode on the heatsink |
| Conformal coating spray | 1 | Controller board |
| For the hinged lid box (design, not drawn yet) | | Stainless piano hinge 1.5 x 25 x 250 mm, EPDM D-profile 9 x 5 mm (2 m), M12 breather vent IP68, 3.2 mm closed-end (sealed) rivets, Sikaflex, 2 webbing straps |

## Already have / free
- MY1016 36 V 350 W motor (boss 32 mm and plate holes 86 x 80 were measured 2026-12-09). **Count the motor pulley teeth: the belt numbers need 22T HTD3M.**
- 4 Makita 18 V packs (free). ESP32 WROOM-32 DevKit (free).

## Steel and aluminium (for the laser shop / metal stock)
| Stock | Amount |
|---|---|
| 4 mm steel S235 sheet | ~250 x 300 mm (all steel parts, `sheets/sheet_4mm_steel.dxf` is 242 x 286) |
| 5 mm aluminium | 92 x 72 mm (heatsink) |
| 1.5 mm aluminium 5754 | ~540 x 550 mm (box + splash tray) |
| Tube 20 x 2 mm | 2 x 365 + 4 x 100 + 1 x 125 (motor spine) = ~1.3 m |
| Tube 12 x 1.5 mm | 2 x 486 + 2 x 259 = ~1.5 m (+ waste) |
| Round bar 40 mm (or 40 x 4 tube) | 20 mm, for the pivot bushing (OD 40, ID 32.1, 14 long, circlip groove) |
| Aluminium round bar for the roller hub | only if you turn the hub yourself (or buy a 125 mm PU wheel with an aluminium core and 6201 bearings) |

## Not from AliExpress
- ESP32 WROOM-32 DevKit (Scoopi gets it free). Not a C3.
- PU roller: turn an alu hub at work (2x 6201, 4 tapped holes for the 48T pulley) with a 125 mm PU tyre.
  **The PU tyre itself is not on any list.** Easiest: buy a 125 mm PU castor wheel with an aluminium core and 6201 bearings (12 mm bore, ~35-40 mm wide) and tap 4 holes in its core.
- ~~Extension spring ~250 N~~ **wait**: the spring design does not work as drawn (see kit/ARM_ASSEMBLY.md). Buy it after the redesign.
- Wire, rivets, rivnuts, gland: check the company stock first.
