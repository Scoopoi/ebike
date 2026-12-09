"""Cut-now set: only the laser parts that do NOT depend on anything still unmeasured.
Writes one DXF per material into cut_now/ (layers CUT and BEND only, no text) + a preview PNG.
Run after make_dxf.py:  python make_cut_now.py

Waiting (do NOT cut yet, see CUT_LIST.md):
  swing_arm, arm_inner, park_lever, park_link - test in PLA on the bike first (make_pla_test.py)
  (motor_hanger: check the 1:1 paper print motor_hanger_1to1.pdf on the motor before cutting)
  box parts     - Makita adapter holes + battery slide-out room not known, box layout may change
"""
import os, ezdxf
import make_dxf as P

GAP = 8
SETS = {   # file name -> (thickness for check_dxf, [(part, function, qty)])
    'cut_now_4mm_steel':     (4,   [('bike_tab', P.bike_tab, 4), ('strut_eye', P.eye, 12), ('latch_plate', P.latch_plate, 4), ('motor_hanger', P.motor_hanger, 1)]),
    'cut_now_5mm_aluminium': (5,   [('heatsink', P.heatsink, 1)]),
    'cut_now_1_5mm_aluminium_5754': (1.5, [('splash_tray', P.splash_tray, 1)]),
}

def strip_text(msp):
    for e in list(msp):
        if e.dxftype() in ('TEXT', 'MTEXT') or e.dxf.layer in ('INFO',): msp.delete_entity(e)

if __name__ == '__main__':
    os.makedirs('cut_now', exist_ok=True)
    for fname, (t, parts) in SETS.items():
        d = P.new(); m = d.modelspace(); y = 0
        for name, fn, qty in parts:
            x = 0; row_h = 0
            for i in range(qty):
                w, h = fn(m, x, y); row_h = max(row_h, h); x += w + GAP
                if x > 250 and i < qty - 1: x = 0; y += h + GAP
            y += row_h + GAP
        strip_text(m)
        d.saveas(f'cut_now/{fname}.dxf')
    try:
        import matplotlib; matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        from ezdxf.addons.drawing import RenderContext, Frontend
        from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
        fig, axs = plt.subplots(1, len(SETS), figsize=(5 * len(SETS), 5))
        for ax, fname in zip(axs, SETS):
            d = ezdxf.readfile(f'cut_now/{fname}.dxf')
            Frontend(RenderContext(d), MatplotlibBackend(ax)).draw_layout(d.modelspace())
            ax.set_title(fname.replace('cut_now_', '').replace('_', ' '), fontsize=10); ax.set_aspect('equal')
        fig.tight_layout(); fig.savefig('cut_now/preview.png', dpi=110)
    except Exception as e:
        print('no preview:', e)
    print('ok')
