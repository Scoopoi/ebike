import ezdxf, numpy as np, json, base64, importlib.util, contextlib, io, sys
from ezdxf import path as zpath
from manifold3d import Manifold, CrossSection, set_circular_segments
set_circular_segments(48)
import os
HERE=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(HERE,'..')+'/'
def load(path,name):
    spec=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(spec)
    sys.path.insert(0,path.rsplit('/',1)[0])
    with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
    return m
def enc(man):
    mm=man.to_mesh(); v=mm.vert_properties[:,:3].astype(np.float32); f=mm.tri_verts.astype(np.uint32)
    return base64.b64encode(v.tobytes()).decode(), base64.b64encode(f.tobytes()).decode()
def dxf_solid(fn,thk):
    msp=ezdxf.readfile(fn).modelspace(); loops=[]
    for e in msp.query('LWPOLYLINE CIRCLE'):
        if e.dxf.layer!='CUT': continue
        pts=np.array([(v.x,v.y) for v in zpath.make_path(e).flattening(0.2)])
        if np.allclose(pts[0],pts[-1]): pts=pts[:-1]
        a=0.5*np.sum(pts[:,0]*np.roll(pts[:,1],-1)-np.roll(pts[:,0],-1)*pts[:,1]); loops.append((abs(a),pts if a>0 else pts[::-1]))
    loops.sort(key=lambda x:-x[0]); cs=CrossSection([loops[0][1].tolist()])
    for _,h in loops[1:]: cs=cs-CrossSection([h.tolist()])
    return Manifold.extrude(cs,thk)
G=[]
def add(name,qty,mat,kind,col,man): v,f=enc(man); G.append(dict(name=name,qty=qty,mat=mat,kind=kind,col=col,v=v,f=f))
d=load(P+'dxf/make_dxf.py','d')
THK={'4 mm steel':4,'5 mm aluminium':5,'1.5 mm aluminium 5754':1.5}
for name,fn,qty,mat in d.PARTS: add(name,qty,mat,'Laser cut (rack + drive)','#9aa3aa' if 'steel' in mat else '#d7dde2',dxf_solid(P+f'dxf/{name}.dxf',THK[mat]))
b=load(P+'dxf/make_box.py','b')
for name,fn,qty in b.PARTS: add(name+' (flat)',qty,'1.5 mm aluminium, laser + bend','Battery box (aluminium)','#d7dde2',dxf_solid(P+f'dxf/{name}.dxf',1.5))
bp=load(P+'box_prints/make_box_prints.py','bp')
# assembled box (for fun)
prof=CrossSection([[(0,0),(310,0),(310,95),(290,115),(80,115),(0,75)]])
outer=Manifold.extrude(prof,170).rotate([90,0,0]).translate([0,85,0])
inner=Manifold.extrude(prof.offset(-1.5,0),167).rotate([90,0,0]).translate([0,83.5,0])
shell=outer-inner-Manifold.cube([110,85,10]).translate([175,-42.5,110])
shell-=Manifold.cube([4,140,10]).translate([-1,-70,33])
asm=shell
F=bp.FLAT
asm=asm+bp.light_pod.transform([[0,0,-1,310],[1,0,0,85-F],[0,-1,0,54]])+bp.light_pod.transform([[0,0,-1,310],[-1,0,0,-(85-F)],[0,1,0,54]])
asm=asm+bp.tail_diffuser.transform([[0,0,-1,0],[-1,0,0,0],[0,1,0,38]])
add('battery box (assembled)',1,'aluminium + printed lid panel','Battery box (aluminium)','#c9d0d6',asm+bp.top_panel.translate([230,0,115]))
for name,man,col,q,mat in [('top_panel',bp.top_panel,'#24282b',1,'ASA/PETG black (dome white)'),('light_pod',bp.light_pod,'#1a1d1f',2,'ASA/PETG'),('tail_diffuser',bp.tail_diffuser,'#d62828',1,'red PETG')]:
    add(name,q,mat,'3D print (battery box)',col,man)
mm=load(P+'phone_mount/make_mount.py','mm')
for name,part,col in [('cradle',mm.cradle,'#2f3438'),('jaw',mm.jaw,'#e2850b'),('jaw_back',mm.jaw_back,'#e2850b'),('clamp_top',mm.clamp_top,'#5a6066'),('clamp_bottom',mm.clamp_bottom,'#5a6066'),('shim_22',mm.shim22,'#1b8a9a'),('shim_25',mm.shim25,'#1b8a9a')]:
    add(name,1,'PETG','3D print (phone mount)',col,part)
def tube(L,od,wall): return (Manifold.cylinder(L,od/2)-Manifold.cylinder(L+2,od/2-wall).translate([0,0,-1])).rotate([0,90,0])
for name,qty,man,mat in [('rack_rail',2,tube(365,20,2),'20x2 steel tube'),('cross_tube',4,tube(100,20,2),'20x2 steel tube'),('rear_strut',2,tube(486,12,1.5),'12x1.5 steel tube'),('front_strut',2,tube(259,12,1.5),'12x1.5 steel tube'),('pivot_bushing',1,(Manifold.cylinder(12,17.5)-Manifold.cylinder(14,11.5).translate([0,0,-1])),'CNC turned steel')]:
    add(name,qty,mat,'Tube / turned','#7d868c',man)
html=open(os.path.join(HERE,'gallery_tpl.html')).read().replace('__DATA__',json.dumps(G))
html=html.replace("const met=p.kind!=='3D print (phone mount)';","const met=!p.kind.startsWith('3D print')&&p.kind!=='Battery box (aluminium)'||p.name.includes('flat')||p.name.includes('assembled');")
open(os.path.join(HERE,'..','model','parts3d.html'),'w').write(html); print(len(G))
