# E-bike kit – parts and features

3D files: `kit/model/ebike_kit_only.glb` (just the kit) and `kit/model/ebike_with_bike.glb` (kit on the bike).
Units: metres (1.0 = 1 m). Y is up, the bike points along +X. The shapes are simple blocks and cylinders
(good for layout and fit), the exact parts are the DXF and STL files.

## Drive
- MY1016 36 V 350 W brushed motor, keeps its own 22T HTD3M pulley
- 125 mm PU roller on 2x 6201 bearings, 48T HTD3M pulley, 366 mm 3M belt (10 mm)
- Swing arm turns around the motor shaft, so the belt never goes slack or tight
- ~250 N spring presses the roller on the tyre
- Park lever: lifts the roller 15 mm off the tyre, for pedalling without the motor

## Rack and mounting
- Steel rack, 20x2 mm tube, welded
- 4 struts that hinge at the rack and fold flat
- 4 red quick pins (on cords) into 4 small steel tabs that stay on the bike
- Whole kit off the bike in about 1 minute, no tools
- Rubber bumpers on the rack ends (they hit the ground first in a loop-out)
- Splash tray under the box

## Battery box
- 1.5 mm aluminium 5754, 310 x 170 x 115 mm, chamfered rear (easier to swing your leg over) and front
- 4 Makita 18 V batteries, 2S2P = 36 V
- Clicks off the rack with 4 TK4001-2 stainless latches
- Fits a school locker: box about 33 x 22 x 17 cm, rack part about 57 x 21 x 17 cm
- Total kit about 11.3 kg

## Electronics
- ESP32 (WROOM-32) controller, own design
- IRFB4110 MOSFET + MBR40100FCT diode on a 5 mm aluminium heatsink in the front wall
- Current sensing (INA181A2 + 2 mOhm shunt), current limit in software
- DS18B20 temperature sensor on the heatsink
- 30 A fuse rated 1000 V DC
- XT90-S anti-spark main plug, XT60 motor plug, GX16 8-pin plug for the bike sensors

## Controls and safety
- Pedal assist only (PAS sensor with 12 magnets). No throttle
- Street mode: 250 W, cuts out at 25 km/h (Danish pedelec rules)
- Turbo (red missile switch): more power, for private land only
- Brake cut: reed switches on both brake levers cut the motor in hardware
- Speed sensor on the rear wheel

## Lights
- 2 white light pods on the sides of the box (1 W LED + 15 deg lens)
- Front light on the handlebar
- Red rear light strip, brighter when braking
- Light sensor on the lid: lights turn on by themselves when it gets dark
- Yellow power switch with a cover, status LED

## Phone and app
- Phone mount for a Galaxy A54 in a rugged ring case, locking jaw, tested with curb bumps
- Phone shows speed, mode, battery and brake (Bluetooth from the ESP32)
- Tracking app (PWA, this repo's root) and NFC tags on the bike
