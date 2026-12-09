"""Phone mount test: front of the bike (handlebar) over all 8 terrains, rigid fork (worst case)."""
import numpy as np, sim
g=9.81
sim.M_FRAME = 6.0          # front wheel + fork + bars + front frame
sim.M_RIDER = 36.0         # 40 % of 90 kg on the bars
sim.K_SAD, sim.C_SAD = 12e3, 700.0   # arms
M_PH = 0.26                # A54 + rugged case
AMP = 1.3                  # foam rattle on top of the bar acceleration
TILT = np.radians(45)      # phone face tilted 45 deg toward you
y_hat = np.array([np.cos(TILT), np.sin(TILT)])     # phone bottom->top (forward-up)
z_hat = np.array([-np.sin(TILT), np.cos(TILT)])    # out of the screen (back-up)
TANPHI = {"Asphalt (rough)":0.1,"Cobblestones":0.3,"Gravel + rocks":0.45,"Pothole 5 cm":0.6,"Speed bump 8 cm":0.5,
          "Curb up 6 cm":0.69,"Curb down 8 cm":0.1,"Drop off a step 20 cm":0.1}
import sys
JAW_TIES, JAW_LOCK, LIP, CLAMP_NM, R_CG = 20.0, 150.0, 395.0, float(sys.argv[1]) if len(sys.argv)>1 else 12.0, 0.085
res={}
for nm,tp in TANPHI.items():
    o=sim.simulate(nm); av=o["af"]*g                     # vertical bar accel (m/s2, 0 = steady)
    ax=-tp*np.maximum(av,0)                               # backward kick from hitting the bump
    F=np.stack([-M_PH*ax, -M_PH*av - M_PH*g],1)*AMP       # inertial force on the phone (fwd, up)
    Fy=F@y_hat; Fz=F@z_hat; Fm=np.hypot(F[:,0],F[:,1])
    res[nm]=dict(v=round(o["v"]*3.6),bar_g=round(float(np.abs(o["af"]).max()),1),jaw=float(max(0,Fy.max())),lip=float(max(0,Fz.max())),
                 bottom=float(max(0,-Fy.min())),torque=float(Fm.max()*R_CG))
print(f'{"terrain":24s}{"km/h":>5s}{"bar g":>7s}{"jaw N":>7s}{"ties?":>7s}{"locked":>8s}{"lips N":>8s}{"clamp Nm":>9s}')
for k,r in res.items():
    print(f'{k:24s}{r["v"]:5d}{r["bar_g"]:7.1f}{r["jaw"]:7.1f}{"OK" if r["jaw"]<JAW_TIES else "SLIP":>7s}{JAW_LOCK/max(r["jaw"],.1):7.1f}x{LIP/max(r["lip"],.1):7.0f}x{CLAMP_NM/r["torque"]:8.1f}x')
