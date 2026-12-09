"""Vertical bump simulation of the rear of Scoopi's bike with the friction-drive kit.
Frame + kit (rigid) on the rear tire, rider coupled through the sprung saddle,
roller swing arm pressed on the tire by a spring. One-sided tire contact,
tire envelope over the road. Outputs peak g, lift-off and part loads."""
import numpy as np, json

g = 9.81
R = 0.339            # 700x28C outer radius (m)
# masses (kg)
M_BOX, M_MOTOR, M_ARM, M_RACK = 4.6, 2.4, 1.1, 1.8
M_KIT = M_BOX + M_MOTOR + M_ARM + M_RACK
M_FRAME = 7.0 + M_KIT           # rear half of bike + wheel + kit (rigid together)
M_RIDER = 54.0                  # rider 90 kg, 60% on saddle/rear
K_TIRE, C_TIRE = 130e3, 150.0   # 700x28 at ~6 bar
K_SAD, C_SAD = 25e3, 900.0      # sprung saddle + body
# roller arm (effective mass at the roller)
F0, K_SP = 250.0, 8e3           # spring preload (N), spring rate (N/m)
K_C, C_C = 100e3, 250.0         # local tire stiffness under roller


def envelope(xs, road, x):
    """Effective road height under a rigid wheel of radius R centred above x."""
    a = 0.12
    m = (xs > x - a) & (xs < x + a)
    u = xs[m] - x
    return np.max(road[m] - (R - np.sqrt(R * R - u * u)))


def terrain(name):
    dx = 0.002
    rng = np.random.default_rng(7)
    if name == "Asphalt (rough)":
        L, v = 60, 25
        xs = np.arange(0, L, dx)
        road = sum(rng.uniform(0.3, 1.5) * 1e-3 * np.sin(2 * np.pi * xs / lam + rng.uniform(0, 6))
                   for lam in [0.05, 0.11, 0.23, 0.5, 1.1, 2.3, 5])
    elif name == "Cobblestones":
        L, v = 30, 25
        xs = np.arange(0, L, dx)
        p = 0.15; ph = xs % p
        road = np.where(ph < 0.02, -0.012, 0.005 * np.sin(np.pi * (ph - 0.02) / (p - 0.02)))
    elif name == "Gravel + rocks":
        L, v = 30, 20
        xs = np.arange(0, L, dx)
        road = np.convolve(rng.normal(0, 0.004, xs.size), np.ones(10) / 10, "same")
        for x0 in np.arange(1, L - 1, 0.55):
            x0 += rng.uniform(-0.15, 0.15); h = rng.uniform(0.02, 0.04); w = rng.uniform(0.05, 0.08)
            m = np.abs(xs - x0) < w / 2
            road[m] = np.maximum(road[m], h * np.cos(np.pi * (xs[m] - x0) / w))
    elif name == "Curb down 8 cm":
        L, v = 8, 20
        xs = np.arange(0, L, dx); road = np.where(xs < 3, 0.08, 0.0)
    elif name == "Curb up 6 cm":
        L, v = 8, 12
        xs = np.arange(0, L, dx); road = np.where(xs < 3, 0.0, 0.06)
    elif name == "Pothole 5 cm":
        L, v = 8, 25
        xs = np.arange(0, L, dx); road = np.where((xs > 3) & (xs < 3.3), -0.05, 0.0)
    elif name == "Speed bump 8 cm":
        L, v = 8, 25
        xs = np.arange(0, L, dx)
        road = np.where((xs > 3) & (xs < 3.4), 0.08 * np.sin(np.pi * (xs - 3) / 0.4), 0.0)
    elif name == "Drop off a step 20 cm":
        L, v = 8, 15
        xs = np.arange(0, L, dx); road = np.where(xs < 3, 0.20, 0.0)
    return xs, road, v / 3.6


def simulate(name, m_arm=M_ARM, f0=F0, rider_seated=True):
    xs, road, v = terrain(name)
    dt = 2e-5
    T = (xs[-1] - 0.3) / v
    n = int(T / dt)
    # effective road under the wheel, sampled on a coarse grid then interpolated
    xq = np.arange(0.15, xs[-1] - 0.15, 0.004)
    eq = np.array([envelope(xs, road, x) for x in xq])
    # static equilibrium
    W = (M_FRAME + M_RIDER) * g
    yf = eq[0] + R - W / K_TIRE      # axle height
    yr = yf + 0.6 - M_RIDER * g / K_SAD
    vf = vr = 0.0
    N0 = f0 + m_arm * g
    x0 = -N0 / K_C; xa = x0; va = 0.0
    ks = K_SAD if rider_seated else K_SAD * 0.25
    out = dict(t=[], af=[], N=[], yf=[], road=[])
    af_prev = 0.0
    air = 0
    for i in range(n):
        t = i * dt; x = 0.15 + v * t
        e = np.interp(x, xq, eq)
        pen = e + R - yf
        Ft = max(0.0, K_TIRE * pen - C_TIRE * vf) if pen > 0 else 0.0
        if pen <= 0: air += 1
        Fs = ks * (yr - yf - 0.6) + C_SAD * (vr - vf)
        af = (Ft + Fs) / M_FRAME - g
        ar = -Fs / M_RIDER - g
        # roller arm in frame coordinates
        N = max(0.0, -K_C * xa - C_C * va) if xa < 0 else 0.0
        aa = (N - f0 - K_SP * (xa - x0) - m_arm * g - m_arm * af) / m_arm
        vf += af * dt; yf += vf * dt
        vr += ar * dt; yr += vr * dt
        va += aa * dt; xa += va * dt
        if i % 50 == 0:
            out["t"].append(t); out["af"].append(af / g); out["N"].append(N)
            out["yf"].append(yf - (eq[0] + R - W / K_TIRE)); out["road"].append(e)
    for k in out: out[k] = np.array(out[k])
    out["air_ms"] = air * dt * 1000
    out["v"] = v
    return out


def loads(peak_up_g):
    """Static-equivalent part loads at the peak upward frame acceleration."""
    n = 1 + peak_up_g                        # load factor incl. gravity
    F = M_KIT * g * n
    # CG and support split (front: seat-stay bosses, rear: dropout eyelets)
    cg = (M_BOX * -40 + M_MOTOR * 150 + M_ARM * 15 + M_RACK * -30) / M_KIT
    front = (cg + 200) / 400; rear = 1 - front
    per_pin = max(front, rear) * F / 2 * 1.08   # strut angle factor
    # rack rail: 20x2 mm steel tube, box load as point load mid-span 400 mm, 2 rails
    W_rail = np.pi / 32 * (20**4 - 16**4) / 20   # mm^3
    M = (M_BOX * g * n) * 400 / 4 / 2            # N*mm
    rail = M / W_rail
    batt = 0.65 * g * n                           # per battery
    return dict(load_factor=n, kit_force_N=F, per_mount_N=per_pin, rail_MPa=rail, battery_N=batt)


if __name__ == "__main__":
    names = ["Asphalt (rough)", "Cobblestones", "Gravel + rocks", "Pothole 5 cm",
             "Speed bump 8 cm", "Curb up 6 cm", "Curb down 8 cm", "Drop off a step 20 cm"]
    res = {}
    for nm in names:
        o = simulate(nm)
        heavy = simulate(nm, m_arm=3.1)     # what if the motor rode on the arm
        up = o["af"].max(); dn = o["af"].min()
        L = loads(up)
        need = 125.0                         # N normal force for full power in the wet (mu 0.4)
        slip = float(np.mean(o["N"] < need) * 100)
        res[nm] = dict(speed_kmh=round(o["v"] * 3.6), peak_up_g=round(up, 2), peak_down_g=round(dn, 2),
                       airborne_ms=round(o["air_ms"], 1), roller_min_N=round(o["N"].min(), 1),
                       roller_max_N=round(o["N"].max(), 1), roller_lowgrip_pct=round(slip, 2),
                       heavyarm_min_N=round(heavy["N"].min(), 1),
                       mount_N=round(L["per_mount_N"]), rail_MPa=round(L["rail_MPa"]),
                       battery_N=round(L["battery_N"]), kit_N=round(L["kit_force_N"]),
                       trace=dict(t=o["t"][::8].round(4).tolist(), y=(o["yf"][::8] * 1000).round(2).tolist(),
                                  af=o["af"][::8].round(3).tolist(), N=o["N"][::8].round(1).tolist()))
        r = res[nm]
        print(f"{nm:24s} {r['speed_kmh']:>3} km/h  up {r['peak_up_g']:5.2f} g  down {r['peak_down_g']:6.2f} g  "
              f"air {r['airborne_ms']:6.1f} ms  roller {r['roller_min_N']:6.1f}-{r['roller_max_N']:6.1f} N  "
              f"lowgrip {r['roller_lowgrip_pct']:5.2f}%  heavyArmMin {r['heavyarm_min_N']:6.1f}  "
              f"mount {r['mount_N']:5d} N  rail {r['rail_MPa']:4d} MPa  batt {r['battery_N']:4d} N")
    json.dump(res, open("sim_results.json", "w"))
    print("kit mass", M_KIT)
