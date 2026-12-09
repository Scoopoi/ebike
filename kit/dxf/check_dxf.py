import ezdxf, glob, math, sys
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union
T={'bike_tab':4,'strut_eye':4,'motor_hanger':4,'swing_arm':4,'arm_inner':4,'park_lever':4,'park_link':4,'latch_plate':4,
   'heatsink':5,'splash_tray':1.5,'box_body':1.5,'box_front':1.5,'box_rear':1.5,'box_lid':1.5,'lid_bracket':1.5,
   'sheet_4mm_steel':4,'sheet_5mm_aluminium':5,'sheet_1_5mm_aluminium_5754':1.5,
   'cut_now_4mm_steel':4,'cut_now_5mm_aluminium':5,'cut_now_1_5mm_aluminium_5754':1.5}
def shapes(m):
    S=[]
    for e in m:
        if e.dxf.layer!='CUT': continue
        if e.dxftype()=='CIRCLE':
            c=e.dxf.center; S.append(('C',Point(c.x,c.y).buffer(e.dxf.radius,64),e.dxf.radius*2))
        elif e.dxftype()=='LWPOLYLINE':
            from ezdxf import path as P_; pts=[(v.x,v.y) for v in P_.make_path(e).flattening(0.05)]
            closed=e.closed or math.dist(pts[0],pts[-1])<0.01
            S.append(('P' if closed else 'OPEN',Polygon(pts) if closed else LineString(pts),None))
    return S
def bends(m): return [LineString([(e.dxf.start.x,e.dxf.start.y),(e.dxf.end.x,e.dxf.end.y)]) for e in m if e.dxftype()=='LINE' and e.dxf.layer=='BEND']
for f in sorted(glob.glob('*.dxf'))+sorted(glob.glob('sheets/*.dxf'))+sorted(glob.glob('cut_now/*.dxf')):
    n=f.split('/')[-1][:-4]
    if n not in T: continue
    t=T[n]; m=ezdxf.readfile(f).modelspace(); S=shapes(m); B=bends(m); probs=[]
    for i,(k,g,d) in enumerate(S):
        if k=='OPEN': probs.append('aaben kontur')
        elif not g.is_valid: probs.append('ugyldig kontur (krydser sig selv)')
        if k=='C' and d< t*0.999: probs.append(f'hul O{d:.1f} < tykkelse {t}')
    # outer contours = polygons not inside another
    polys=[(k,g,d) for k,g,d in S if k!='OPEN']
    for i in range(len(polys)):
        for j in range(i+1,len(polys)):
            a,b=polys[i][1],polys[j][1]
            if a.boundary.intersects(b.boundary): 
                c=a.centroid; probs.append(f'konturer ROERER/OVERLAPPER ved ({b.centroid.x:.1f},{b.centroid.y:.1f})')
            else:
                inside=a.contains(b) or b.contains(a)
                gap=a.boundary.distance(b.boundary)
                if gap < t*0.999 and (inside or True):
                    probs.append(f'kun {gap:.2f} mm materiale mellem konturer ved ({b.centroid.x:.0f},{b.centroid.y:.0f})')
    for bl in B:
        for k,g,d in polys:
            dd=bl.distance(g)
            if 0<dd< 2*t+1.5 or (dd==0 and not g.contains(bl)):
                if g.area< 1e5: probs.append(f'hul {dd:.1f} mm fra bukkelinje (min {2*t+1.5:.1f}) ved ({g.centroid.x:.0f},{g.centroid.y:.0f})')
    print(f'== {n} ({t} mm): '+('OK' if not probs else str(len(probs))+' problemer'))
    for p in sorted(set(probs)): print('   ',p)
