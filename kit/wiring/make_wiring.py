"""Draws wiring_diagram.svg for the e-bike kit."""
W, H = 1960, 1000
o = []
RED, BLK, ORG, BLU, GRN, GRY, PUR = '#d62828', '#222', '#e2850b', '#1f5fbf', '#1d8a3a', '#777', '#7a3fb0'
def ln(pts, c=BLK, w=2, dash=None):
    o.append(f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
def tx(x, y, s, size=13, c=BLK, a='start', b=False):
    s = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{a}"' + (' font-weight="700"' if b else '') + f'>{s}</text>')
def box(x, y, w, h, title, lines=(), c=BLK, fill='#fff'):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="2"/>')
    tx(x + 8, y + 18, title, 14, c, b=True)
    for i, l in enumerate(lines): tx(x + 8, y + 36 + i * 16, l, 12, '#333')
def dot(x, y, c=BLK): o.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>')

tx(30, 38, 'E-bike kit - wiring diagram', 24, b=True)
tx(30, 60, 'Red = battery + (2.5 mm²)   Black = ground (2.5 mm²)   Orange = 12 V   Blue = 5 V   Purple = 3.3 V   Green = signals (0.25 mm²)', 13, '#444')

# ---------- battery ----------
box(30, 90, 250, 210, 'Battery 2S2P  (30-42 V)', ['4x Makita 18 V 4 Ah in docks', '2 in series = 36 V string', '2 strings in parallel', 'Docks: 1.5 mm² wires'], BLK, '#eef6f7')
for i, (bx, by) in enumerate([(45, 180), (150, 180), (45, 240), (150, 240)]):
    o.append(f'<rect x="{bx}" y="{by}" width="90" height="45" rx="4" fill="#1b8a9a"/>'); tx(bx + 45, by + 28, f'18 V #{i+1}', 12, '#fff', 'middle')
tx(155, 296, '(#1+#2 in series) || (#3+#4 in series)', 11, '#333', 'middle')
# + out and - out
ln([(280, 130), (330, 130)], RED, 4); ln([(280, 270), (300, 270), (300, 690)], BLK, 4)
box(330, 112, 90, 36, 'XT90-S', [], BLK); tx(375, 165, 'anti-spark plug', 11, '#555', 'middle')
ln([(420, 130), (450, 130)], RED, 4)
box(450, 112, 100, 36, 'Fuse 30 A', [], RED); tx(500, 165, 'rated 58 V DC+', 11, RED, 'middle')
# + BUS
ln([(550, 130), (1110, 130)], RED, 5); tx(560, 122, '+BUS 30-42 V', 13, RED, b=True)
# - BUS
ln([(300, 690), (1110, 690)], BLK, 5); tx(310, 710, 'GROUND (-BUS)', 13, BLK, b=True)

# ---------- power stage ----------
# caps
ln([(600, 130), (600, 300)], RED, 3); ln([(600, 340), (600, 690)], BLK, 3)
o.append('<line x1="580" y1="300" x2="620" y2="300" stroke="#222" stroke-width="3"/><line x1="580" y1="312" x2="620" y2="312" stroke="#222" stroke-width="3"/>')
ln([(600, 312), (600, 340)], BLK, 3)
tx(628, 300, 'Caps: 2x 470 µF 100 V', 12); tx(628, 315, '+ 1 µF film, close to MOSFET', 12)
# motor
ln([(760, 130), (760, 200)], RED, 4)
o.append('<circle cx="760" cy="235" r="34" fill="#f3f3f3" stroke="#222" stroke-width="2"/>'); tx(760, 241, 'M', 20, BLK, 'middle', True)
tx(700, 200, 'Motor +', 12, '#333', 'end'); tx(810, 228, 'MY1016 36 V 350 W', 12); tx(810, 244, 'plug: XT60', 12, '#555')
ln([(760, 269), (760, 380)], BLK, 4); dot(760, 340); tx(700, 345, 'Motor -', 12, '#333', 'end')
# flyback diode
ln([(900, 130), (900, 240)], RED, 3); ln([(900, 290), (900, 340), (760, 340)], BLK, 3)
o.append('<polygon points="885,290 915,290 900,262" fill="#222"/><line x1="885" y1="260" x2="915" y2="260" stroke="#222" stroke-width="3"/>')
ln([(900, 240), (900, 260)], RED, 3)
tx(925, 272, 'Diode MBR40100FCT', 12); tx(925, 288, 'middle pin to +BUS', 12, '#555'); tx(925, 304, 'on heatsink', 12, '#555')
# mosfet
box(720, 380, 80, 90, 'IRFB4110', ['D top', 'G left', 'S bottom'], BLK, '#f7f7f7'); tx(810, 430, 'on heatsink + DS18B20', 12, '#555')
ln([(760, 470), (760, 520)], BLK, 4)
# shunt
box(735, 520, 50, 70, '', [], BLK, '#ffe9c9'); tx(760, 560, '2 mΩ', 11, BLK, 'middle'); tx(795, 545, 'Shunt', 12, BLK, b=True)
ln([(760, 590), (760, 690)], BLK, 4)
# INA181
box(840, 520, 160, 78, 'INA181A2 (gain 50)', ['IN+ = shunt top', 'IN- = shunt bottom', 'VS 3.3 V, REF GND'], BLU)
ln([(785, 530), (840, 540)], GRN, 2); ln([(785, 580), (840, 575)], GRN, 2)
ln([(1000, 560), (1150, 560), (1150, 438), (1200, 438)], GRN, 2); tx(845, 618, 'OUT -> 10k -> GPIO32, +1 µF to GND (filter)', 11, GRN)
# gate driver
box(470, 380, 170, 110, 'TC4420 gate driver', ['VDD = 12 V (+1 µF, 100 nF)', 'IN: 10k to GND', 'OUT -> 10 Ω -> Gate', 'Gate-Source: 10k'], ORG)
ln([(640, 430), (720, 425)], GRN, 2); tx(652, 420, '10 Ω', 11)
ln([(470, 410), (420, 410)], GRN, 2); tx(330, 405, 'IN <- 1k <- GPIO25', 12, GRN)
# brake diodes
box(330, 425, 130, 60, 'Brake cut', ['2x BAT85 diodes:', 'IN -|>|- brake L / R'], RED, '#fff3f3')
tx(330, 505, 'Brake pulls IN low = motor off,', 11, RED); tx(330, 520, 'even if the ESP32 crashes', 11, RED)

# battery voltage divider -> GPIO33
ln([(1100, 130), (1100, 330)], RED, 2); box(1085, 330, 30, 40, '', [], BLK); tx(1122, 352, '100k', 11)
ln([(1100, 370), (1100, 470)], GRN, 2); dot(1100, 404, GRN); ln([(1100, 404), (1200, 404)], GRN, 2)
box(1085, 470, 30, 40, '', [], BLK); tx(1122, 490, '6.8k', 11); tx(1122, 504, '+100nF', 10, '#555'); ln([(1100, 510), (1100, 690)], BLK, 2)
# ---------- aux power ----------
ln([(900, 130), (900, 90), (1200, 90)], RED, 3)
box(1200, 70, 120, 40, 'Yellow switch', [], ORG, '#fff8d6'); tx(1260, 125, '(covered, ON/OFF)', 11, '#555', 'middle')
ln([(1320, 90), (1350, 90)], RED, 3)
box(1350, 70, 140, 40, '12 V, 3 A', [], ORG); tx(1420, 125, '(DC-DC 20-60 V in, 3 A+)', 11, '#555', 'middle')
ln([(1490, 90), (1530, 90), (1530, 150)], ORG, 3)
box(1480, 150, 160, 40, 'Mini buck -> 5 V', [], BLU); tx(1560, 205, '(from 12 V, any small buck)', 11, '#555', 'middle')
ln([(1530, 90), (1660, 90)], ORG, 3); tx(1570, 82, '12 V: TC4420, lights', 11, ORG)

# ---------- ESP32 ----------
EX, EY, EW, EH = 1200, 260, 200, 640
box(EX, EY, EW, EH, 'ESP32 DevKit', ['(WROOM module)', 'VIN = 5 V   GND = ground', '3V3 -> pot, LDR, INA181,', 'pull-ups'], PUR, '#f6f0fb')
ln([(1560, 190), (1560, 230), (1300, 230), (1300, 260)], BLU, 3); tx(1310, 250, 'VIN 5 V', 11, BLU)
pins = [
 ('GPIO25', 'PWM -> 1k -> TC4420 IN', None),
 ('GPIO33', 'Battery voltage', None),
 ('GPIO32', 'Current (INA181)', None),
 ('GPIO35', 'Assist knob', 'Pot 6639S 5k: ends to 3V3 + GND, wiper -> pin'),
 ('GPIO36', 'Light sensor', 'LDR from 3V3 to pin, 10k from pin to GND'),
 ('GPIO27', 'PAS sensor', 'PAS hall (12 magnets): 5 V, GND, out -> pin, 10k to 3V3'),
 ('GPIO26', 'Speed sensor', 'Wheel hall: 5 V, GND, out -> pin, 10k to 3V3'),
 ('GPIO14', 'Brake L', 'Reed switch L (magnet on lever): pin <-> GND, + BAT85 to TC4420 IN, 10k to 3V3'),
 ('GPIO13', 'Brake R', 'Reed switch R: same as left'),
 ('GPIO19', 'Turbo switch', 'Red covered switch: pin <-> GND (no resistor, internal pull-up)'),
 ('GPIO21', 'Turbo LED', 'pin -> 220 Ω -> LED in red switch -> GND'),
 ('GPIO4',  'Heatsink temp', 'DS18B20: 3V3, GND, data -> pin, 4.7k data to 3V3'),
 ('GPIO23', 'White lights', 'AO3400 (as tail). Per LED: 12 V -> 22 Ω 3 W -> LED -> drain. 2 pods + front'),
 ('GPIO18', 'Red tail', 'AO3400 MOSFET: same, 12 V -> tail strip -> drain'),
 ('GPIO22', 'Status LED', 'pin -> 220 Ω -> 5 mm LED in the top panel -> GND'),
]
for i, (g, f, d) in enumerate(pins):
    y = EY + 110 + i * 34
    tx(EX + 8, y + 4, g, 12, PUR, b=True); tx(EX + 70, y + 4, f, 11, '#333')
    if d:
        ln([(EX + EW, y), (EX + EW + 30, y)], GRN, 2); tx(EX + EW + 36, y + 4, d, 11, '#222')
    else:
        pass

# ---------- plugs ----------
box(30, 760, 520, 130, 'Plugs between box and bike (kit comes off)', [
 '1) Motor: XT60 (2 wires, 2.5 mm²)',
 '2) Bike harness: GX16 8-pin plug:',
 '   1 = 5 V   2 = GND   3 = front light -   4 = brake L   5 = brake R',
 '   6 = PAS   7 = speed sensor   8 = 12 V (front light +, 22 Ω 3 W in the box)',
 'Main power: XT90-S on the battery side (pull to cut everything)'], BLK, '#f7fafa')
box(580, 760, 470, 130, 'Rules', [
 'All grounds join at ONE point: the shunt bottom.',
 'Keep power wires short: caps, MOSFET, diode close together.',
 'Never power the ESP32 from USB AND 5 V at the same time.',
 'Test first with 2 batteries in series (no parallel) + lamp in series.',
 'Fuse rating must be 58 V DC or more (42 V full battery).',
 'Always use 4 Makita packs with the SAME charge (charge them together).'], RED, '#fff7f7')
box(30, 910, 1020, 70, 'Software sees', [
 'No throttle. Normal = pedal assist 250 W, off at 25 km/h.  Turbo (red switch) = pedal assist, full power - private land only.',
 'Brakes cut the motor in hardware AND software.  Heatsink: less power from 80 °C, off at 100 °C.  Battery: less power under 33 V, off at 32 V.'], GRY)

svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Arial, Helvetica, sans-serif"><rect width="100%" height="100%" fill="#fff"/>' + ''.join(o) + '</svg>'
open('wiring_diagram.svg', 'w').write(svg); print('ok')
