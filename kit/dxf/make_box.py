"""Aluminium battery box, 1.5 mm 5754 (bends well). Flat patterns with bend lines.  python make_box.py
Box outside: 310 long x 170 wide x 115 high. Rear 100 high with a 15 mm 45 deg chamfer up to 115 (easier to swing your leg over; batteries + docks are 95 mm tall), 20 mm chamfer at the front.
Layers: CUT, BEND (with text: direction + angle), INFO.
Bend data: inside radius 1.5 mm, K 0.4 -> 90 deg bend allowance 3.3 mm. Ask the shop to check with their press."""
import math, ezdxf
from make_dxf import new, rrect, hole, slot, label, M3, M4

T, RI = 1.5, 1.5
BA90 = math.pi / 2 * (RI + 0.4 * T)        # 3.30
OFF = RI + T                                # 3.0  (bend tangent set-back from outside)
L, W = 310.0, 170.0
def H(x):                                   # outside height along the box (x from the rear)
    if x <= 15: return 100 + x
    if x <= 290: return 115
    return 115 - (x - 290)
RIV = 3.3                                   # 3.2 mm pop rivets
# lid_bracket after bending: rivet leg outside = 12 + OFF - BA90/2 = 13.35; rivnut hole 9 + OFF - BA90/2 = 10.35 from the wall
BR_TOP = 12 + OFF - BA90/2                  # top of the bracket above its rivet-leg edge
LID_Y  = W/2 - T - (9 + OFF - BA90/2)       # lid screw from the box centre line (73.15)
def bendline(m, p1, p2, text):
    m.add_line(p1, p2, dxfattribs={'layer': 'BEND'})
    m.add_text(text, height=3, dxfattribs={'layer': 'BEND'}).set_placement(((p1[0]+p2[0])/2 + 2, (p1[1]+p2[1])/2 + 1.5))
def poly(m, pts): m.add_lwpolyline(pts, close=True, dxfattribs={'layer': 'CUT'})

def box_body(m, ox, oy):
    """Floor + both side walls in one sheet. 2 bends, UP 90."""
    fy = W / 2 - OFF                        # floor flat half width 82
    fl = fy + BA90                          # flap starts
    xs = [0, 15, 290, 310]
    top = [(x, fl + H(x) - OFF) for x in xs]
    pts = [(ox + x, oy - y) for x, y in top] + [(ox + x, oy + y) for x, y in reversed(top)]
    poly(m, pts)
    for s in (-1, 1): bendline(m, (ox, oy + s*(fy + BA90/2)), (ox + L, oy + s*(fy + BA90/2)), 'UP 90')
    # floor: battery docks (slots so you can line them up), latches, rubber feet
    for cx in (62.5, 177.5):
        for cy in (-42, 42):
            for dx in (-40, 40): slot(m, ox+cx+dx, oy+cy-6, ox+cx+dx, oy+cy+6, M4)
    for cx in (45, 260):
        for s in (-1, 1): hole(m, ox+cx-8.5, oy+s*72, 6.2); hole(m, ox+cx+8.5, oy+s*72, 6.2)   # TK4001-2 latch body: 2x 6 mm holes, 17 mm apart (M5 bolts)
    for cx in (25, 290):
        for s in (-1, 1): hole(m, ox+cx, oy+s*58, 8)
    # side walls: light pods (front), lid brackets
    for s in (-1, 1):
        yp = oy + s*(fl + 54 - OFF)
        hole(m, ox+250, yp, M4); hole(m, ox+290, yp, M4); hole(m, ox+270, yp, 8)
        for x in (110, 190, 270):
            yb = oy + s*(fl + H(x) - OFF - (BR_TOP - 5 + 1.0))   # bracket top 1 mm under the wall top (rivnut flange)
            hole(m, ox+x-6, yb, RIV); hole(m, ox+x+6, yb, RIV)
    label(m, ox, oy + fl + 125, 'box_body x1  1.5 mm aluminium 5754  (floor + sides)')
    return L, 2 * (fl + 112)

def wall(m, ox, oy, h, name, extra):
    """Front / rear wall with 3 flanges bent INTO the box (rivet to floor and sides)."""
    w, F, R = W - 2*T, 12.0, 3.0
    face_h = h - T
    poly(m, [(ox, oy), (ox+R, oy), (ox+R, oy-F), (ox+w-R, oy-F), (ox+w-R, oy), (ox+w, oy), (ox+w+F, oy+R),
             (ox+w+F, oy+face_h-R), (ox+w, oy+face_h), (ox, oy+face_h), (ox-F, oy+face_h-R), (ox-F, oy+R)])
    bendline(m, (ox, oy), (ox+w, oy), 'UP 90'); bendline(m, (ox, oy), (ox, oy+face_h), 'UP 90'); bendline(m, (ox+w, oy), (ox+w, oy+face_h), 'UP 90')
    for x in (20, w/2, w-20): hole(m, ox+x, oy-7, RIV)        # 7 mm from bend: rivet hole stays round
    for y in (15, face_h/2, face_h-15):
        hole(m, ox-7, oy+y, RIV); hole(m, ox+w+7, oy+y, RIV)
    extra(m, ox, oy, w, face_h)
    label(m, ox, oy+face_h+6, name + '  1.5 mm aluminium 5754')
    return w + 2*F, face_h + F

def front_extra(m, ox, oy, w, fh):
    cx, cy = ox + w/2, oy + 40
    rrect(m, cx-28, cy-18, 56, 36, 3)                          # heatsink window (plate 80x60 inside). 4.3 mm metal to the screw holes
    for dx in (-34, 34):
        for dy in (-24, 24): hole(m, cx+dx, cy+dy, M3)
    hole(m, ox + w - 28, oy + 22, 20)                          # cable gland: motor + bar plug
def rear_extra(m, ox, oy, w, fh):
    cx, cy = ox + w/2, oy + 38
    rrect(m, cx-70, cy-5, 140, 10, 2)                          # tail light slot
    hole(m, cx-77, cy, M3); hole(m, cx+77, cy, M3)

def box_lid(m, ox, oy):
    """Lid: rear chamfer, flat top, front chamfer. 2 bends, DOWN 45 each."""
    seg = [math.hypot(15, 15), 275.0, math.hypot(20, 20)]
    u1, u2, u3 = seg[0], seg[0]+seg[1], sum(seg)
    X = lambda x: u1 + (x - 15)                                # box x (from the rear) -> lid flat x
    rrect(m, ox, oy - W/2, u3, W, 4)
    bendline(m, (ox+u1, oy-W/2), (ox+u1, oy+W/2), 'DOWN 45'); bendline(m, (ox+u2, oy-W/2), (ox+u2, oy+W/2), 'DOWN 45')
    pc = X(225)                                                   # printed top panel centre (panel 122 long ends 4 mm before the 45 bend)
    rrect(m, ox+pc-48, oy-36, 96, 72, 4)                       # window: screw holes have 5 mm metal around them
    for dx in (-61+6, 61-6):
        for dy in (-48.5+6, 48.5-6): hole(m, ox+pc+dx, oy+dy, M3)
    for x in (110, 190, 270):
        for s in (-1, 1): hole(m, ox + X(x), oy + s*LID_Y, 4.5)        # right over the M4 rivnut in lid_bracket
    label(m, ox, oy + W/2 + 5, 'box_lid x1  1.5 mm aluminium 5754')
    return u3, W

def lid_bracket(m, ox, oy):
    """x6. Bend 90. Rivet leg 12 mm (to the side wall), top leg 16 mm with M4 rivnut (6 mm hole) for the lid screw."""
    rrect(m, ox, oy, 24, 28, 2); bendline(m, (ox, oy+12), (ox+24, oy+12), 'UP 90')
    hole(m, ox+6, oy+5, RIV); hole(m, ox+18, oy+5, RIV); hole(m, ox+12, oy+21, 6.0)
    return 24, 28

PARTS = [('box_body', box_body, 1), ('box_front', lambda m, x, y: wall(m, x, y, 95, 'box_front x1', front_extra), 1),
         ('box_rear', lambda m, x, y: wall(m, x, y, 100, 'box_rear x1', rear_extra), 1),
         ('box_lid', box_lid, 1), ('lid_bracket', lid_bracket, 6)]
if __name__ == '__main__':
    for name, fn, q in PARTS:
        d = new(); fn(d.modelspace(), 0, 0); d.saveas(f'{name}.dxf')
    print('ok')
