# E-bike kit – build pack

Folders:

| Folder | What |
|---|---|
| `dxf/` | Laser files, one per part + `all_parts_sheet.dxf`. `make_dxf.py` makes them again if you change a number |
| `esp32/ebike_controller/` | ESP32 code (Arduino IDE) |
| `wiring/` | Wiring diagram (PNG + SVG) |
| `app/` | Tracking app (put it online, open on the phone) |
| `box_prints/` | Printed box parts: top panel, light pods (x2), tail diffuser |
| `phone_mount/` | Phone mount for the A54 in its case |
| `nfc/` | What to write on the NFC tags |

---

## 1. Measure first (2 things I could not see)

1. **Motor boss Ø: measured 32 mm.** The bushing is ID 32.1, OD 40 (`PIVOT_OD`), and the swing arm turns on it.
2. **Motor plate holes: measured 86 x 80 mm** centre to centre (`MOTOR_HOLES`). Hold the 1:1 print
   `dxf/cut_now/motor_hanger_1to1.pdf` (print at 100 %) on the motor plate before cutting.

Also: print the swing arm, park lever and link in PLA first and test them on the bike. Cheap, and you find mistakes before steel.

## 2. Laser parts (`dxf/`)

Layers: `CUT` = cut, `BEND` = bend line (do not cut), `DRILL` = centre marks to drill by hand (do not cut), `INFO` = names (turn off before cutting). Units mm.

| Part | Qty | Material | Notes |
|---|---|---|---|
| bike_tab | 4 | 4 mm steel | M5 slot on eyelet / lock boss, 6 mm hole for quick pin |
| strut_eye | 12 | 4 mm steel | 8 on strut ends, 4 welded on rails as hinge lugs |
| motor_hanger | 1 | 4 mm steel | Top edge welds to front cross tube + rails |
| swing_arm | 1 | 4 mm steel | Outer arm plate. Slot at roller = belt tension ±4 mm |
| arm_inner | 1 | 4 mm steel | Inner arm plate, turns on the bushing. See `ARM_ASSEMBLY.md` |
| park_lever | 1 | 4 mm steel | |
| park_link | 1 | 4 mm steel | Test length with a printed one |
| latch_plate | 4 | 4 mm steel | Weld under rails, latch keeper rivets on |
| heatsink | 1 | 5 mm aluminium | 7 holes laser cut 2.5 mm, then tap M3 (clean up with a 2.5 mm drill first if the holes are rough) |
| splash_tray | 1 | 1.5 mm aluminium | Bend the 10 mm lip down |

### Battery box (aluminium 5754, 1.5 mm, laser + bend) – made by `make_box.py`
| Part | Qty | Notes |
|---|---|---|
| box_body | 1 | Floor + both sides, 2 bends UP 90. Holes for docks, latches, feet, pods, lid brackets |
| box_front | 1 | 3 flanges bent into the box. Heatsink window + cable gland |
| box_rear | 1 | 3 flanges. Tail light slot |
| box_lid | 1 | Flat lid, one bend DOWN 45 at the front. Window for the printed top panel |
| lid_bracket | 6 | Bend 90. Rivet to the sides, M4 rivnut for the lid screws |
Bend lines are on layer BEND with the direction and angle. Inside radius 1.5 mm, K 0.4 – ask the shop to check with their press.
Assemble with 3.2 mm pop rivets: flange holes are cut, drill the matching holes in the body when you fit it.
Box outside: 310 x 170 x 115 mm. With light pods: 214 mm wide.

## 3. Tubes and turned parts (cut to fit on the bike)

| Part | Qty | Size | Length |
|---|---|---|---|
| Rack rail | 2 | 20×2 mm S235 tube | 365 mm |
| Cross tube | 4 | 20×2 mm tube | 100 mm (fish-mouth both ends, 120 mm centres) |
| Motor spine | 1 | 20×2 mm tube | about 125 mm. Fish-mouth the rear end onto the front cross tube, on the centre line, on the outer side of the hanger. Weld the hanger's top band flat to its side (2 long fillet welds) |
| Rear strut | 2 | 12×1.5 mm tube | about 486 mm hole-to-hole. Tack, test, then weld |
| Front strut | 2 | 12×1.5 mm tube | about 259 mm hole-to-hole |
| Pivot bushing | 1 | CNC turned steel | OD 40 (`PIVOT_OD`), ID 32.1 (boss 32 + 0.1), 14 mm long, circlip groove, weld to hanger. See `ARM_ASSEMBLY.md` |
| Rubber bumpers | 2 | 25 mm rubber | Rail rear ends |

**Cross tube positions** (centres, measured from the rail rear end): **0, 60, 215, 360 mm.**
Never put a cross tube between 230 and 350 mm: the roller sits right under there and would hit it (in the old model the tube at 297 mm touched the roller, and hit it 15 mm deep when parked).
60 and 215 mm are under the splash tray holes (tray rear end 45 mm from the rail rear end).
The motor hanger does not reach the rack by itself (its rear edge is 5 mm in front of the front cross tube), so it hangs on the motor spine.

Slot the strut tube ends, push a strut_eye in, weld. Hinge at the top: M6 bolt + nylock through rail lug and strut eye (snug, it must still fold).

## 4. Electronics

See `wiring/wiring_diagram.png`. Parts on top of what you have:
IRFB4110, TC4420, MBR40100FCT (fully insulated), 2× BAT85, INA181A2, 2 mΩ shunt (2512, **2 W or more**: 25 A in Turbo = 1.25 W), 2× 470 µF 100 V + 1 µF film,
12 V converter **3 A or more, 60 V in** (the XL7015 gives only 0.8 A: 3 white LEDs pull 1.2 A when on), small 5 V buck,
2× AO3400, DS18B20, LDR, resistors (1k, 10k, 10 Ω, 100k, 6.8k, 4.7k, 220 Ω, 100 Ω), XT90-S, XT60, 30 A fuse **rated 58 V DC or more**,
8-pin waterproof plug, PAS sensor (12 magnets), speed sensor, 2 reed switches + 2 small 5 mm magnets (DIY brake sensors: magnet on the lever, reed on the lever body, closes when you pull. Cover the glass in heat-shrink), 4 TK4001-2 latches (6 with the hinged lid), 4× 6 mm ball-lock quick pins, 5k pot (6639S) + knob, 5 mm status LED, 2 NFC stickers.
Full list with what is still missing: `SHOPPING.md` in the repo root.

Use an ESP32 board with a **WROOM** module (not WROVER: it uses pins 16/17 for memory).

## 5. ESP32 code

1. Arduino IDE → Boards Manager → install **esp32 by Espressif**.
2. Library Manager → install **OneWire** and **DallasTemperature**.
3. Open `ebike_controller.ino`, board **ESP32 Dev Module**, upload.
4. Serial monitor 115200. Check speed, cadence, battery volts, assist knob and temperature.

What it does: no throttle, everything is pedal controlled. Normal = pedal assist up to 250 W, fades out 23→25 km/h.
Turbo = red switch, pedal assist with full power (knob sets it), no limit, 1 s soft start, **private land only**. Turbo needs the switch OFF at power-up.
Brakes cut the motor in hardware and software. Heatsink: less power from 80 °C, off at 100 °C. Battery: less power under 33 V, off at 32 V.
Turbo motor guard: about 1 min over the motor rating, then it holds 14 A until the motor cools.
If the code freezes for 1 s, the ESP32 restarts and the motor stops.
**Batteries: always use 4 packs with the same charge (charge them together).** Makita packs do not stop by themselves when empty; the controller stops at 16 V per pack.
Lights: white pods run at ~60 % in code (22 Ω resistor would get too hot at 100 %). Red tail always on, brake = 3 flashes then bright. White pods on when dark. Bluetooth: works with normal bike apps (speed/cadence) + the own app.

I could only check the code for typing errors here, not run it on a real ESP32. So test step by step.

## 6. First power-up (do it in this order)

1. ESP32 on USB only, no battery. Check every sensor in the serial monitor (brakes, PAS, speed, pot, light, temp).
2. Bike on a stand, **roller parked** (lever up). Only 2 batteries in series (no parallel). Fuse in.
3. Motor off the rack, on the bench. Pedal-assist test by hand-turning the PAS. Check the brake cuts it.
4. Feel the heatsink after 5 min at full. Then mount everything and do a slow ride.

## 7. App

1. Make a free GitHub account → new repo `ebike` → upload the 5 files in `app/`.
2. Repo Settings → Pages → Deploy from branch `main`, folder `/root`. After a minute: `https://YOURNAME.github.io/ebike/`
   (Or your own server – it must be **https**, Bluetooth needs it.)
3. On the A54 open the address in **Chrome** → menu → **Install app**.
4. Tap **Connect to bike**, pick "E-Bike Scoopi". Settings → Demo mode lets you test with no bike.
5. Auto-connect from the NFC tag: Chrome → `chrome://flags` → "Use the new permissions backend for Web Bluetooth" → Enabled.
   Without it, it works too, but you tap Connect once.

The app logs: speed, distance, time, avg/max, Wh used, Wh/km, Turbo time, GPS route (coloured by speed), GPX export.
Rides are saved on the phone. A ride keeps going if the app reloads.

## 8. NFC

See `nfc/NFC_tags.txt`.
