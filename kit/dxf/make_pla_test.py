"""PLA test copies of the moving parts, same shape as the laser DXF, 4 mm thick.  python make_pla_test.py
Writes pla_test/<part>.stl. Print them, bolt them on the bike, check the swing and the park lever before cutting steel."""
import os, math, ezdxf
import make_dxf as D
from ezdxf import path as P
from manifold3d import CrossSection, Manifold

PARTS = ['swing_arm', 'arm_inner', 'park_lever', 'park_link']
T = 4.0

def loops(fn):
    out = []
    for e in ezdxf.readfile(fn).modelspace():
        if e.dxf.layer != 'CUT': continue
        pts = [(v.x, v.y) for v in P.make_path(e).flattening(0.05)]
        if len(pts) > 2: out.append(pts)
    return out

def sarea(p): return sum(a[0]*b[1] - b[0]*a[1] for a, b in zip(p, p[1:] + p[:1])) / 2
def area(p): return abs(sarea(p))
def ccw(p): return p if sarea(p) > 0 else p[::-1]   # manifold drops clockwise loops, so every loop must be counter-clockwise

if __name__ == '__main__':
    os.makedirs('pla_test', exist_ok=True)
    for n in PARTS:
        L = sorted(loops(f'{n}.dxf'), key=area, reverse=True)
        body = Manifold.extrude(CrossSection([ccw(L[0])]), T)
        for h in L[1:]:
            body -= Manifold.extrude(CrossSection([ccw(h)]), T + 2).translate([0, 0, -1])
        if n == 'arm_inner':   # 90 deg countersink, 12.5 mm, on the hanger side (z = 0) for the DIN 7991 M6 spacer screws
            c = (42, 42)
            for x, y in D.spacer_pts(c):
                body -= Manifold.cylinder(6.25 - 3.1 + 0.01, 6.25, 3.1, 48).translate([x, y, -0.01])
        mesh = body.to_mesh()
        import numpy as np
        v = np.array(mesh.vert_properties)[:, :3]; f = np.array(mesh.tri_verts)
        with open(f'pla_test/{n}.stl', 'w') as s:
            s.write(f'solid {n}\n')
            for a, b, c in f:
                s.write('facet normal 0 0 0\n outer loop\n')
                for i in (a, b, c): s.write(f'  vertex {v[i][0]:.4f} {v[i][1]:.4f} {v[i][2]:.4f}\n')
                s.write(' endloop\nendfacet\n')
            s.write(f'endsolid {n}\n')
        print(n, 'ok', round(body.volume() / 1000, 1), 'cm3')
