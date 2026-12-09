"""Bike + kit geometry (mm). Origin = rear axle centre. x forward, y up, z left.
Built from Scoopi's measurements; checks clearances between parts."""
import numpy as np, json

R_TIRE, W_TIRE = 339, 28          # 700x28C
R_FEND = 339                      # fender removed: check against the tire itself
BB = np.array([434.0, -70.0])     # chainstay ~440, BB drop 70
U = np.array([-0.292, 0.956])     # seat tube direction (73 deg)
ST_R = 16                         # seat tube radius (31.8 mm tube)
def st(t): return BB + U * t
SS_JOINT = st(490)                # seat stays meet seat tube (~6 cm above tire top level)
TT_JOINT = st(530)
CLAMP = st(700)                   # seat clamp
SADDLE_BOTTOM_Y = 619             # 28 cm above tire top
SADDLE_REAR_X = CLAMP[0] - 100    # saddle sticks out 10 cm behind post
BOSS = SS_JOINT * 0.55            # threaded lock boss on each seat stay
EYELET = np.array([-12.0, 22.0])  # dropout eyelet

# --- kit ---
RACK_Y = 470                      # rail centre height (13 cm above tire top)
RAIL_Z, RAIL_D = 60, 20
RACK_X = (-250, 115)            # rails stop before the motor
BOX = dict(x0=-200, x1=110, z=85, y0=RACK_Y + RAIL_D / 2 + 2, h=115)
MOTOR = np.array([180.0, 415.0])  # motor shaft
BRACKET = 115                     # square motor plate (stuck on motor)
MOTOR_R, MOTOR_L = 54, 100
PD20, PD40 = 22 * 3 / np.pi, 48 * 3 / np.pi   # names kept: PD20 = motor pulley (22T HTD3M), PD40 = roller pulley (48T)
BELT_L = 366
# belt centre distance for 22T/48T on 366 mm belt
C = 130.0
for _ in range(50):
    C = (BELT_L - np.pi * (PD20 + PD40) / 2 - (PD40 - PD20) ** 2 / (4 * C)) / 2
R_ROLL = 62.5
# roller centre: on circle R_TIRE+R_ROLL around axle and circle C around motor shaft
d = np.linalg.norm(MOTOR); r1, r2 = R_TIRE + R_ROLL, C
a = (r1**2 - r2**2 + d**2) / (2 * d); h = np.sqrt(r1**2 - a**2)
u = MOTOR / d; p = u * a
ROLL = p + np.array([-u[1], u[0]]) * h

def fender_y(x): return np.sqrt(max(R_FEND**2 - x**2, 0))
def dist_point_line(p, a, b):
    ab = b - a; t = np.clip(np.dot(p - a, ab) / np.dot(ab, ab), 0, 1); return np.linalg.norm(p - (a + ab * t))

checks = []
def chk(name, gap, need):
    checks.append(dict(name=name, gap_mm=round(float(gap), 1), need_mm=need, ok=bool(gap >= need)))

bx0, bx1 = MOTOR[0] - BRACKET / 2, MOTOR[0] + BRACKET / 2
by0, by1 = MOTOR[1] - BRACKET / 2, MOTOR[1] + BRACKET / 2
chk("Motor plate vs tire", min(by0 - fender_y(x) for x in np.linspace(bx0, bx1, 50)), 15)
# seat tube surface vs motor plate right edge across plate height
gaps = []
for y in np.linspace(by0, by1, 30):
    t = (y - BB[1]) / U[1]; xs = BB[0] + U[0] * t
    gaps.append(xs - ST_R - bx1)
chk("Motor plate vs seat tube", min(gaps), 10)
chk("Motor body vs seat stays", MOTOR[1] - MOTOR_R - MOTOR[0] * SS_JOINT[1] / SS_JOINT[0], 20)
chk("Motor body vs rail ends (x)", (MOTOR[0] - MOTOR_R) - RACK_X[1], 8)
chk("Roller top vs battery box floor", BOX["y0"] - (ROLL[1] + R_ROLL), 20)
chk("Roller vs tire (should touch, ~0)", abs(np.linalg.norm(ROLL) - (R_TIRE + R_ROLL)), 0)
chk("Battery box vs saddle (box front behind saddle rear)", SADDLE_REAR_X - BOX["x1"], 10)
chk("Battery box top vs saddle bottom (height)", SADDLE_BOTTOM_Y - (BOX["y0"] + BOX["h"]), 15)
chk("Rack rail vs tire top", RACK_Y - RAIL_D / 2 - R_FEND, 60)
# front strut from rail (x=120) to boss vs motor plate left edge
FS_TOP = np.array([95.0, RACK_Y])
RS_TOP = np.array([-200.0, RACK_Y])
# struts run at z 43..70, outside the fender (+-22) and tire; check right strut vs motor body (z -5..-105)
chk("Front strut vs motor body", min(dist_point_line(MOTOR, FS_TOP, BOSS) - MOTOR_R, 999), 10)
chk("Struts outside tire width (z)", 43 - 14, 10)
# roller brake fin (r~80, z 40..52) vs left rear strut near the eyelet (z~68)
chk("Rear strut vs roller brake fin (z)", 68 - 52, 10)
chk("Motor plate vs top tube/seat tube joint", np.linalg.norm(TT_JOINT - np.array([bx1, by1])) - ST_R, 10)
geo = dict(R_TIRE=R_TIRE, W_TIRE=W_TIRE, R_FEND=R_FEND, BB=BB.tolist(), SS_JOINT=SS_JOINT.tolist(),
           TT_JOINT=TT_JOINT.tolist(), CLAMP=CLAMP.tolist(), SADDLE_BOTTOM_Y=SADDLE_BOTTOM_Y,
           SADDLE_REAR_X=float(SADDLE_REAR_X), BOSS=BOSS.tolist(), EYELET=EYELET.tolist(), RACK_Y=RACK_Y,
           RAIL_Z=RAIL_Z, RAIL_D=RAIL_D, RACK_X=RACK_X, BOX=BOX, MOTOR=MOTOR.tolist(), BRACKET=BRACKET,
           MOTOR_R=MOTOR_R, MOTOR_L=MOTOR_L, PD20=PD20, PD40=PD40, C=C, R_ROLL=R_ROLL, ROLL=ROLL.tolist(),
           FS_TOP=FS_TOP.tolist(), RS_TOP=RS_TOP.tolist(), U=U.tolist(), checks=checks)
json.dump(geo, open("geometry_pu.json", "w"), indent=1)
print("belt centre distance", round(C, 1), "roller centre", ROLL.round(1), "angle ahead of top",
      round(np.degrees(np.arctan2(ROLL[0], ROLL[1])), 1))
for c in checks: print(("OK  " if c["ok"] else "FAIL"), f"{c['name']:52s} gap {c['gap_mm']:7.1f}  need {c['need_mm']}")
