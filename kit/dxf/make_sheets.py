"""Nest all laser parts: ONE DXF per material sheet, packed tight.  python make_sheets.py
Run make_dxf.py and make_box.py first. Gap between parts and to the edge: GAP mm."""
import os, math, ezdxf
from ezdxf.math import Matrix44
from ezdxf import bbox
import rectpack
from make_dxf import new, PARTS as P1
from make_box import PARTS as P2

GAP = 6.0
MAT = {}
for name, fn, qty, mat in P1: MAT.setdefault(mat, []).append((name, qty))
for name, fn, qty in P2: MAT.setdefault('1.5 mm aluminium 5754', []).append((name, qty))

def part_box(name):
    doc = ezdxf.readfile(f'{name}.dxf'); ents = [e for e in doc.modelspace() if e.dxf.layer in ('CUT', 'BEND', 'DRILL')]
    b = bbox.extents(ents); return doc, ents, b

os.makedirs('sheets', exist_ok=True)
summary = []
for mat, items in MAT.items():
    rects, src = [], {}
    k = 0
    for name, qty in items:
        doc, ents, b = part_box(name)
        for q in range(qty):
            rects.append((b.size.x + GAP, b.size.y + GAP, k)); src[k] = (name, doc, ents, b); k += 1
    total = sum(w * h for w, h, _ in rects)
    best = None
    lo = max(max(w, h) for w, h, _ in rects)
    for W in range(int(lo), int(lo + math.sqrt(total) * 3), 5):          # try sheet widths, keep the smallest area
        p = rectpack.newPacker(rotation=True, pack_algo=rectpack.MaxRectsBssf, sort_algo=rectpack.SORT_AREA)
        for w, h, i in rects: p.add_rect(w, h, i)
        p.add_bin(W, 10000); p.pack()
        placed = p.rect_list()
        if len(placed) < len(rects): continue
        H = max(y + h for _, x, y, w, h, _ in placed); area = W * H * (1 + 0.5 * abs(math.log(W / H)))   # tight but not a thin strip
        if best is None or area < best[0]: best = (area, W, H, placed)
    area, W, H, placed = best
    used = max(x + w for _, x, y, w, h, _ in placed)
    out = new(); msp = out.modelspace()
    for _, x, y, w, h, i in placed:
        name, doc, ents, b = src[i]
        rot = (abs((b.size.x + GAP) - w) > 0.01)                           # rectpack turned it 90 deg
        m = Matrix44.translate(-b.extmin.x, -b.extmin.y, 0)
        if rot: m = m @ Matrix44.z_rotate(math.pi / 2) @ Matrix44.translate(b.size.y, 0, 0)
        m = m @ Matrix44.translate(x + GAP, y + GAP, 0)
        for e in ents:
            c = e.copy(); c.transform(m); msp.add_entity(c)
    SW, SH = used + GAP, H + GAP
    msp.add_lwpolyline([(0, 0), (SW, 0), (SW, SH), (0, SH)], close=True, dxfattribs={'layer': 'INFO'})
    parts_txt = ', '.join(f'{n} x{q}' for n, q in items)
    msp.add_text(f'{mat}  -  sheet {SW:.0f} x {SH:.0f} mm  -  {parts_txt}', height=5, dxfattribs={'layer': 'INFO'}).set_placement((0, SH + 4))
    fname = 'sheet_' + mat.replace(' mm ', 'mm_').replace(' ', '_').replace('.', '_') + '.dxf'
    out.saveas('sheets/' + fname)
    summary.append((fname, mat, SW, SH, total / (SW * SH) * 100, parts_txt))
for s in summary: print(f'{s[0]:38s} {s[2]:5.0f} x {s[3]:5.0f} mm  used {s[4]:3.0f} %   {s[5]}')
