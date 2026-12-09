"""Phone mount for Galaxy A54 WITH case. Prints on a 220x220 bed. Units mm.
Change the numbers at the top and run:  python make_mount.py
Parts: cradle.stl, jaw.stl, jaw_back.stl, clamp_top.stl, clamp_bottom.stl, shim_22.stl, shim_25.stl
"""
import numpy as np, trimesh
from manifold3d import Manifold, set_circular_segments
set_circular_segments(72)

# Scoopi's rugged case: 167 x 84 mm, ~14 mm at the edge, ring + camera slider stick out ~4-5 mm
RAIL     = 7.0    # side rails lift the case so the ring floats free
EDGE     = 14.0   # case thickness at the edge
GAP      = RAIL + EDGE + 1.0
WIDTH_IN = 88.0   # space between the side wings (case 84 + foam)
LIP      = 7.0    # how far the lips reach over the screen edge (was 4)
PAD      = 3.0    # block under the camera slider (holds the NFC tag). Slider sticks out ~4 -> 7-4 = 3
BAR      = 31.8   # handlebar where the clamp goes. Shims make it fit 22.2 and 25.4 too
M5, M4   = 5.5, 3.4  # M4 = self-tapping hole in the jaw tongue

def box(x0, x1, y0, y1, z0, z1): return Manifold.cube([x1-x0, y1-y0, z1-z0]).translate([x0, y0, z0])
def cyl_z(x, y, z0, z1, r): return Manifold.cylinder(z1-z0, r).translate([x, y, z0])
def cyl_x(x0, x1, y, z, r): return Manifold.cylinder(x1-x0, r).rotate([0, 90, 0]).translate([x0, y, z])
def hexnut(x, y, z0, z1, af=8.2): return Manifold.cylinder(z1-z0, af/np.sqrt(3), circular_segments=6).translate([x, y, z0])

T = 6.0                       # back plate thickness
TOP = T + GAP                 # inside of the lips
L = 196                       # plate length

# ---------- cradle ----------
c = box(-36, 36, 0, L, 0, T)                                  # back plate
c += box(-WIDTH_IN/2-3, WIDTH_IN/2+3, -4, 30, 0, T)           # wide foot for side wings
c += box(-40, 40, -4, 0, 0, TOP+4)                            # bottom wall
c += box(-40, 40, -4, LIP, TOP, TOP+4)                        # bottom lip over the screen edge (bigger)
for s in (-1, 1):                                             # side wings stop sideways slip
    c += box(s*WIDTH_IN/2 if s > 0 else -WIDTH_IN/2-3, WIDTH_IN/2+3 if s > 0 else -WIDTH_IN/2, -4, 30, 0, TOP-4)
c -= box(-8, 8, -5, LIP+1, T, TOP+5)                          # gap for the charger plug
c -= box(-6, 6, 150, 191, -1, T+1)                            # slot for the top jaw
for s in (-1, 1):                                             # side rails (foam on top), stop below the camera slider
    c += box(26 if s > 0 else -36, 36 if s > 0 else -26, 6, 105, T, T+RAIL)
c += box(-25, 25, 112, 148, T, T+PAD)                         # pad under the camera slider
c -= box(-15, 15, 123, 149, T+PAD-1.2, T+PAD+1)               # NFC tag pocket: tag centre 137 mm from case bottom (your red dot)
for y in (23, 53):                                            # 2x M5x16 button head down into the clamp
    c -= cyl_z(0, y, -1, T+1, M5/2)
    c -= cyl_z(0, y, T-3, T+1, 5.2)                           # head sits flush under the foam
for x in (-22, 22):                                           # M4x16 flat head from the front = peg for the rubber bands
    c -= cyl_z(x, 110, -1, T+1, 4.4/2); c -= Manifold.cylinder(2.3, 2.2, 4.2).translate([x, 110, T-2.3])
cradle = c

# ---------- top jaw (slides in the slot, rubber bands pull it down) ----------
j = box(-32, 32, 0, 6, T, TOP+4)                              # wall that touches the phone top
j += box(-32, 32, -LIP, 6, TOP, TOP+4)                        # lip over the screen edge (bigger)
j += box(-5.6, 5.6, 0, 14, 0, T)                              # tongue in the slot
j -= cyl_z(0, 7, 0, T-0.5, M4/2)                              # screw from the back
jaw = j

# ---------- plate behind the slot (holds the jaw, rubber bands hook here) ----------
b = box(-18, 18, -5, 19, -4, 0)
b -= cyl_z(0, 7, -5, 1, 4.5/2); b -= cyl_z(0, 7, -5, -2.5, 4.2)
for s in (-1, 1): b += box(s*18 if s > 0 else -24, 24 if s > 0 else -18, 9, 15, -4, 0) + box(s*21 if s > 0 else -24, 24 if s > 0 else -21, 9, 15, -8, -4)  # hooks
jaw_back = b

# ---------- handlebar clamp (rotate it on the bar to tilt the phone) ----------
R_in, R_out, W = BAR/2 + 0.2, BAR/2 + 6, 24
ring = cyl_x(-W/2, W/2, 0, 0, R_out) - cyl_x(-W/2-1, W/2+1, 0, 0, R_in)
ears = box(-W/2, W/2, -R_out-11, R_out+11, -7, 7)
ears -= cyl_z(0, -(R_out+5.5), -8, 8, M5/2) + cyl_z(0, R_out+5.5, -8, 8, M5/2)
ears -= cyl_x(-W/2-1, W/2+1, 0, 0, R_in)
body = ring + ears
top = body ^ box(-50, 50, -60, 60, 0.6, 60)
top -= hexnut(0, -(R_out+5.5), 3.5, 8) + hexnut(0, R_out+5.5, 3.5, 8)  # nut traps on top of the ears
plat = box(-20, 20, -22, 22, R_out-1, R_out+7)                # cradle holes are 30 mm apart
web = box(-W/2, W/2, -8, 8, 0.6, R_out)                       # stiff middle
clamp_top = top + plat + web - cyl_x(-W/2-1, W/2+1, 0, 0, R_in)
for y in (-15, 15):
    clamp_top -= cyl_z(0, y, R_out-8, R_out+8, M5/2)
    clamp_top -= hexnut(0, y, R_out-8, R_out+2)               # nut slides in from the side, under the platform
clamp_bottom = body ^ box(-50, 50, -60, 60, -60, -0.6)

def shim(d_in):
    s = cyl_x(-W/2, W/2, 0, 0, BAR/2) - cyl_x(-W/2-1, W/2+1, 0, 0, d_in/2 + 0.1)
    return s - box(-W, W, -1, 1, 0, 30)                       # split so it squeezes
shim22, shim25 = shim(22.2), shim(25.4)

def save(m, name, rot=None):
    mesh = m.to_mesh(); t = trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts)
    if rot is not None: t.apply_transform(rot)
    t.apply_translation(-t.bounds[0]); t.export(name)
    return t
Rx = lambda a: trimesh.transformations.rotation_matrix(np.radians(a), [1, 0, 0])
Ry = lambda a: trimesh.transformations.rotation_matrix(np.radians(a), [0, 1, 0])
out = {
 'cradle.stl': save(cradle, 'cradle.stl'),                 # print back flat on the bed
 'jaw.stl': save(jaw, 'jaw.stl', Rx(-90)),
 'jaw_back.stl': save(jaw_back, 'jaw_back.stl'),
 'clamp_top.stl': save(clamp_top, 'clamp_top.stl', Rx(180)),
 'clamp_bottom.stl': save(clamp_bottom, 'clamp_bottom.stl'),
 'shim_22.stl': save(shim22, 'shim_22.stl', Ry(90)),
 'shim_25.stl': save(shim25, 'shim_25.stl', Ry(90)),
}
for n, t in out.items(): print(f'{n:18s} {np.round(t.extents,1)} mm  watertight={t.is_watertight}  vol={t.volume/1000:.1f} cm3')
