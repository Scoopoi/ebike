"""Printed parts for the aluminium battery box.  python make_box_prints.py
top_panel.stl   - switches, light sensor dome, status LED. Plastic = Bluetooth gets out. (ASA/PETG, black)
light_pod.stl   - print 2. Cone pod, flat side screws to the box side. 20 mm LED star + 20 mm lens at the front. (ASA/PETG)
tail_diffuser.stl - red/clear PETG strip in the rear slot, LED strip inside.
"""
import numpy as np, trimesh
from manifold3d import Manifold, CrossSection, set_circular_segments
set_circular_segments(96)
SW_HOLE = 12.2      # covered toggle switch thread (most are 12 mm). Measure yours!
LDR = 5.2
def box(x0, x1, y0, y1, z0, z1): return Manifold.cube([x1-x0, y1-y0, z1-z0]).translate([x0, y0, z0])
def cz(x, y, z0, z1, r, seg=None): return (Manifold.cylinder(z1-z0, r, circular_segments=seg) if seg else Manifold.cylinder(z1-z0, r)).translate([x, y, z0])

# ---------- top panel (sits in the 96 x 72 lid window, 122 x 97 outside) ----------
p = Manifold.extrude(CrossSection.square([122, 97]).translate([-61, -48.5]), 3)           # flange on the lid
p += Manifold.extrude(CrossSection.square([95, 71]).translate([-47.5, -35.5]), 1.5).translate([0, 0, -1.5])  # plug into the window
for dx in (-55, 55):
    for dy in (-42.5, 42.5): p -= cz(dx, dy, -2, 4, 1.7) + cz(dx, dy, 1.6, 3.1, 3.2)       # M3 countersunk-ish
for y in (-26, 26): p -= cz(20, y, -2, 4, SW_HOLE/2)                                         # yellow power (left) / red Turbo (right)
p -= cz(40, 0, -2, 4, 2.6)                                                                   # status LED 5 mm
dome = Manifold.sphere(12).translate([-36, 0, 2.5]) ^ box(-56, -16, -20, 20, 2.5, 20)
dome -= Manifold.sphere(10).translate([-36, 0, 2.5]); dome -= cz(-36, 0, 0, 20, LDR/2)
p = p + dome - cz(-36, 0, -2, 3.5, 10)                                                       # light sensor dome (print white/clear)
top_panel = p

# ---------- light pod: cone, flat lens face at the front, tip at the back ----------
Lp, Rp, SQ = 113.0, 24.0, 0.75          # length, front radius, squash (width / height)
outer = Manifold.cylinder(Lp, Rp, 0.5).scale([SQ, 1, 1])                                   # axis = z (front at z=0, tip at z=Lp)
inner = Manifold.cylinder(Lp - 14, Rp - 2.2, 0.5).scale([SQ, 1, 1]).translate([0, 0, -0.01])
pod = outer - inner
LX = 6.0                                                                                     # lens centre, a bit out from the box
pod -= Manifold.cylinder(6, 10.2).translate([LX, 0, -0.01])                                 # 20 mm LED star + lens seat
FLAT = -4.0                                                                               # flat side (against the box): x = FLAT
pod = pod ^ box(FLAT, 40, -40, 40, 0, Lp)
for z in (20, 60):                                                                           # 2 bosses 40 mm apart for M4 screws from inside the box
    b = Manifold.cylinder(10, 5.5).rotate([0, 90, 0]).translate([FLAT, 0, z]) - Manifold.cylinder(11, 1.7).rotate([0, 90, 0]).translate([FLAT - 0.5, 0, z])
    pod += b ^ outer
pod -= Manifold.cylinder(8, 4).rotate([0, 90, 0]).translate([FLAT - 1, 0, 40])               # wire hole (matches the 8 mm hole in the box side)
light_pod = pod

# ---------- tail diffuser ----------
t = box(-80, 80, -10, 10, 0, 2)                                                               # flange outside the rear wall
t += box(-69.5, 69.5, -4.6, 4.6, -6, 0)                                                       # plug through the 140 x 10 slot
t -= box(-67.5, 67.5, -3.4, 3.4, -7, 1.2)                                                     # channel for the LED strip, 1.2 mm face left = diffuser
t -= cz(-77, 0, -1, 3, 1.7) + cz(77, 0, -1, 3, 1.7)
tail_diffuser = t

def save(m, name, rot=None):
    mm = m.to_mesh(); tm = trimesh.Trimesh(mm.vert_properties[:, :3], mm.tri_verts)
    if rot is not None: tm.apply_transform(rot)
    tm.apply_translation(-tm.bounds[0]); tm.export(name)
    print(f'{name:20s} {np.round(tm.extents, 1)} mm  watertight={tm.is_watertight}')
if __name__ == '__main__':
    R = lambda a, ax: trimesh.transformations.rotation_matrix(np.radians(a), ax)
    save(top_panel, 'top_panel.stl', R(180, [1, 0, 0]))     # flat face down
    save(light_pod, 'light_pod.stl', R(-90, [0, 1, 0]))     # flat side down
    save(tail_diffuser, 'tail_diffuser.stl', R(180, [1, 0, 0]))
