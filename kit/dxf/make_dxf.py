"""E-bike kit laser parts. All sizes in mm. Change a number and run again:  python make_dxf.py
Layers: CUT = cut lines, BEND = bend lines (do not cut), INFO = part name text (turn off before cutting)."""
import math, ezdxf

BOSS_D     = 32.0   # round boss around the motor shaft (measured 2026-12-09)
PIVOT_OD   = 40.0   # OD of the pivot bushing (ID = BOSS_D + 0.1, 4 mm wall). The swing arm turns on it
MOTOR_HOLES = (86.0, 80.0)  # motor plate bolt pattern, centre to centre (measured 2026-12-09). Its own slots give extra play
BELT_C     = 129.8  # motor shaft -> roller axle, 22T/48T HTD3M with 366 mm belt
ROLLER_AX  = 12.2   # PU wheel axle hole (12 mm bolt)
PIN        = 6.2    # 6 mm quick pins and M6 hinge bolts
M5, M4, M3 = 5.5, 4.4, 3.4

def rrect(msp, x, y, w, h, r):
    p = [(x+r, y, 0), (x+w-r, y, math.tan(math.pi/8)), (x+w, y+r, 0), (x+w, y+h-r, math.tan(math.pi/8)),
         (x+w-r, y+h, 0), (x+r, y+h, math.tan(math.pi/8)), (x, y+h-r, 0), (x, y+r, math.tan(math.pi/8))]
    msp.add_lwpolyline([(a, b, 0, 0, c) for a, b, c in p], format='xyseb', close=True, dxfattribs={'layer': 'CUT'})

def hole(msp, x, y, d): msp.add_circle((x, y), d/2, dxfattribs={'layer': 'CUT'})

def slot(msp, x1, y1, x2, y2, w):
    a = math.atan2(y2-y1, x2-x1); nx, ny = -math.sin(a)*w/2, math.cos(a)*w/2
    msp.add_lwpolyline([(x1+nx, y1+ny, 0, 0, 0), (x2+nx, y2+ny, 0, 0, -1), (x2-nx, y2-ny, 0, 0, 0), (x1-nx, y1-ny, 0, 0, -1)],
                       format='xyseb', close=True, dxfattribs={'layer': 'CUT'})

def hull2(msp, c1, r1, c2, r2):
    """outline around two circles (external tangents)"""
    (x1, y1), (x2, y2) = c1, c2; d = math.dist(c1, c2); a = math.atan2(y2-y1, x2-x1); b = math.acos((r1-r2)/d)
    t1, t2 = a+b, a-b
    P = lambda c, r, t: (c[0]+r*math.cos(t), c[1]+r*math.sin(t))
    A1, A2 = P(c1, r1, t1), P(c2, r2, t1); B2, B1 = P(c2, r2, t2), P(c1, r1, t2)
    bulge = lambda sweep: math.tan(sweep/4)
    sw2 = (t1 - t2) % (2*math.pi); sw1 = 2*math.pi - sw2   # arc at c2 from t2 to t1 (ccw), arc at c1 from t1 to t2
    pts = [(*B1, bulge(0)), (*B2, bulge(sw2)), (*A2, 0), (*A1, bulge(sw1))]
    msp.add_lwpolyline([(x, y, 0, 0, b) for x, y, b in pts], format='xyseb', close=True, dxfattribs={'layer': 'CUT'})

def label(msp, x, y, t, h=4): msp.add_text(t, height=h, dxfattribs={'layer': 'INFO'}).set_placement((x, y))

# ---------------- parts: each draws itself at (ox, oy) ----------------
def bike_tab(m, ox, oy):        # x4, 4 mm steel. M5 slot -> eyelet / lock boss, 6 mm hole -> quick pin
    rrect(m, ox, oy, 50, 25, 5); slot(m, ox+8, oy+12.5, ox+15, oy+12.5, M5); hole(m, ox+38, oy+12.5, PIN)
    return 50, 25
def eye(m, ox, oy):             # x12, 4 mm steel. 8 strut-end eyes + 4 hinge lugs on the rails
    r = 9; m.add_lwpolyline([(ox, oy, 0, 0, 0), (ox+21, oy, 0, 0, 1), (ox+21, oy+2*r, 0, 0, 0), (ox, oy+2*r, 0, 0, 0)],
                            format='xyseb', close=True, dxfattribs={'layer': 'CUT'}); hole(m, ox+21, oy+r, PIN)
    return 30, 18
def motor_hanger(m, ox, oy):    # x1, 4 mm steel. Top edge welds to the front cross tube + both rails
    HW = 55                        # half width. Roller tyre edge is 67 mm from the motor centre (63 with the belt slot), so 55 leaves ~8 mm
    rrect(m, ox, oy, 2*HW, 135, 6); cx, cy = ox+HW, oy+135-65
    hole(m, cx, cy, BOSS_D + 1)    # clears the motor boss; the bushing is welded around this hole
    for sx in (-1, 1):
        for sy in (-1, 1): hole(m, cx+sx*MOTOR_HOLES[0]/2, cy+sy*MOTOR_HOLES[1]/2, 6.6)   # M6 to the motor plate slots
    hole(m, cx-32, oy+20, M5)      # spring anchor (clear of the motor holes)
    hole(m, cx+32, oy+20, PIN)     # park lever pivot (clear of the motor holes)
    return 2*HW, 135
# 2-part arm: the outer plate (swing_arm) sits outside the motor pulley, ~41 mm from the motor plate, and holds the roller.
# The inner plate (arm_inner) turns on the short bushing. 2 spacers join them BEHIND the pivot, away from the belt.
SPACER_R, SPACER_A = 33.0, 135.0   # spacer bolts: radius from the pivot, +-angle from the arm line (0 deg = towards the roller)
def spacer_pts(c):
    a = math.radians(SPACER_A); return [(c[0]+SPACER_R*math.cos(a), c[1]+s*SPACER_R*math.sin(a)) for s in (1, -1)]

def hull_circles(m, circles, seg=2.0):
    """closed outline = convex hull of circles [(x, y, r)], as a polyline with ~seg degree steps"""
    pts = [(x+r*math.cos(math.radians(a)), y+r*math.sin(math.radians(a))) for x, y, r in circles for a in [i*seg for i in range(int(360/seg))]]
    pts = sorted(set((round(px, 4), round(py, 4)) for px, py in pts))
    def half(P):
        h = []
        for p in P:
            while len(h) >= 2 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1]) - (h[-1][1]-h[-2][1])*(p[0]-h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h
    lo, up = half(pts), half(pts[::-1])
    m.add_lwpolyline(lo[:-1] + up[:-1], close=True, dxfattribs={'layer': 'CUT'})

def arm_inner(m, ox, oy):       # x1, 4 mm steel. Turns on the 40 mm bushing, held by a DIN 471 circlip
    c = (ox+42, oy+42)
    hull_circles(m, [(*c, 30)] + [(x, y, 9) for x, y in spacer_pts(c)])
    hole(m, *c, PIVOT_OD + 0.2)
    for x, y in spacer_pts(c): hole(m, x, y, PIN)   # countersink 90 deg to 12.5 mm on the HANGER side (by hand): flat-head M6 sits flush
    return 72, 84

def swing_arm(m, ox, oy):       # x1, 4 mm steel. Outer plate: roller axle in the slot (belt tension), spacers to arm_inner
    c1 = (ox+42, oy+42); c2 = (ox+42+BELT_C, oy+42)
    hull_circles(m, [(*c1, 30), (*c2, 18)] + [(x, y, 9) for x, y in spacer_pts(c1)])
    hole(m, *c1, 24)               # clearance for the motor shaft end / pulley nut (the arm does NOT turn on this hole)
    for x, y in spacer_pts(c1): hole(m, x, y, PIN)
    slot(m, c2[0]-4, c2[1], c2[0]+4, c2[1], ROLLER_AX)
    hole(m, c1[0]+70, c1[1], M5)   # spring hook
    hole(m, c1[0]+100, c1[1], PIN) # park lever link
    return BELT_C + 72, 84
def park_lever(m, ox, oy):      # x1, 4 mm steel
    c1 = (ox+10, oy+10); c2 = (ox+100, oy+10); hull2(m, c1, 10, c2, 8)
    hole(m, *c1, PIN); hole(m, c1[0]+22, c1[1], PIN); return 118, 20
def park_link(m, ox, oy):       # x1, 4 mm steel. Test length with a printed copy first
    c1 = (ox+8, oy+8); c2 = (ox+8+55, oy+8); hull2(m, c1, 8, c2, 8); hole(m, *c1, PIN); hole(m, *c2, PIN); return 71, 16
def box_floor(m, ox, oy):       # x1, 1.5 mm steel
    rrect(m, ox, oy, 310, 170, 8)
    for x in (10, 300):
        for y in (10, 160): hole(m, ox+x, oy+y, M4)            # shell screws
    for x in (45, 260):
        for y in (8, 162): slot(m, ox+x-5, oy+y, ox+x+5, oy+y, M4)  # latch bodies (pop rivet / M4)
    for x in (55, 285):
        for y in (25, 145): hole(m, ox+x, oy+y, 8)             # rubber feet
    hole(m, ox+290, oy+85, 20)                                 # motor + bar cable gland
    return 310, 170
def drill(m, x, y):             # centre mark on layer DRILL (not cut): drill 2.5 mm + tap M3 by hand
    for dx, dy in ((2, 0), (0, 2)): m.add_line((x-dx, y-dy), (x+dx, y+dy), dxfattribs={'layer': 'DRILL'})
def heatsink(m, ox, oy):        # x1, 5 mm aluminium. 7 holes laser cut 2.5 mm, then tap M3 by hand
    rrect(m, ox, oy, 80, 60, 4)
    for x, y in ((25, 38), (55, 38), (40, 14), (6, 6), (74, 6), (6, 54), (74, 54)): hole(m, ox+x, oy+y, 2.5)
    m.add_text('7x 2.5 mm -> tap M3', height=3, dxfattribs={'layer': 'INFO'}).set_placement((ox+22, oy+24))
    return 80, 60
def splash_tray(m, ox, oy):     # x1, 1.5 mm aluminium. Bend the 10 mm front lip down 90 deg
    rrect(m, ox, oy, 200, 95, 3); m.add_line((ox+190, oy), (ox+190, oy+95), dxfattribs={'layer': 'BEND'})
    for x in (15, 170):
        for y in (12, 83): hole(m, ox+x, oy+y, M4)
    return 200, 95

def latch_plate(m, ox, oy):     # x4, 4 mm steel. Weld under the rails, latch hook rivets on
    rrect(m, ox, oy, 32, 16, 3); hole(m, ox+7.5, oy+8, 4.2); hole(m, ox+24.5, oy+8, 4.2); return 32, 16   # TK4001-2 keeper: 2x 4 mm holes, 17 mm apart (checked on the seller drawing 2026-12-09)

PARTS = [('bike_tab', bike_tab, 4, '4 mm steel'), ('strut_eye', eye, 12, '4 mm steel'), ('motor_hanger', motor_hanger, 1, '4 mm steel'),
         ('swing_arm', swing_arm, 1, '4 mm steel'), ('arm_inner', arm_inner, 1, '4 mm steel'), ('park_lever', park_lever, 1, '4 mm steel'), ('park_link', park_link, 1, '4 mm steel'),
         ('heatsink', heatsink, 1, '5 mm aluminium'), ('splash_tray', splash_tray, 1, '1.5 mm aluminium 5754'), ('latch_plate', latch_plate, 4, '4 mm steel')]

def new():
    d = ezdxf.new('R2010', setup=True); d.units = ezdxf.units.MM
    d.layers.add('CUT', color=1); d.layers.add('BEND', color=5); d.layers.add('INFO', color=8); d.layers.add('DRILL', color=3); return d

if __name__ == '__main__':
    sheet = new(); sm = sheet.modelspace(); y = 0
    for name, fn, qty, mat in PARTS:
        d = new(); w, h = fn(d.modelspace(), 0, 0); label(d.modelspace(), 0, h+5, f'{name}  x{qty}  {mat}')
        d.saveas(f'{name}.dxf')
        x = 0
        for i in range(qty):
            fn(sm, x, y); x += w + 8
            if x > 400 and i < qty-1: x = 0; y += h + 8
        label(sm, 0, y+h+3, f'{name} x{qty} - {mat}', 3); y += h + 18
    sheet.saveas('all_parts_sheet.dxf'); print('ok')
