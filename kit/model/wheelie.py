"""Wheelie cases: all weight on the rear wheel, kit tilted; front-drop; loop-out crash onto the rack end."""
import numpy as np, json, sim
g=9.81
res={}
# --- 1) riding a wheelie: rider (90 kg) and the front half of the bike now all on the rear tyre
def wheelie_ride(name, pitch_deg):
    sim.M_RIDER=90.0; sim.M_FRAME=15.0+sim.M_KIT
    o=sim.simulate(name)
    sim.M_RIDER=54.0; sim.M_FRAME=7.0+sim.M_KIT
    up=o['af'].max(); th=np.radians(pitch_deg)
    n=1+up
    F=sim.M_KIT*g*n
    along=F*np.sin(th); normal=F*np.cos(th)          # load along the rack (towards the back) and across it
    mount=(0.55*normal/2+along/4)*1.08
    rail=(sim.M_BOX*g*n*np.cos(th))*400/4/2/464      # 20x2 tube
    batt=0.65*g*n
    return dict(speed_kmh=round(o['v']*3.6),peak_up_g=round(up,2),roller_min_N=round(o['N'].min(),1),
                mount_N=round(mount),rail_MPa=round(rail),battery_N=round(batt),pitch=pitch_deg,
                battery_along_N=round(0.65*g*n*np.sin(th)),
                trace=dict(t=o['t'][::8].round(4).tolist(),y=(o['yf'][::8]*1000).round(2).tolist(),af=o['af'][::8].round(3).tolist(),N=o['N'][::8].round(1).tolist()))
res['Wheelie on asphalt']=wheelie_ride('Asphalt (rough)',35)
res['Wheelie on cobbles']=wheelie_ride('Cobblestones',35)
res['Wheelie over a pothole']=wheelie_ride('Pothole 5 cm',35)
# --- 2) balance point with and without the kit (CG over the rear contact patch)
rider=(90,300,1000); bike=(15,450,550); kit=(sim.M_KIT,10,830)   # mass, x ahead of rear axle (mm), height above ground (mm)
def bal(parts):
    m=sum(p[0] for p in parts); x=sum(p[0]*p[1] for p in parts)/m; y=sum(p[0]*p[2] for p in parts)/m
    return np.degrees(np.arctan2(x,y))
res['balance_no_kit_deg']=round(bal([rider,bike]),1); res['balance_with_kit_deg']=round(bal([rider,bike,kit]),1)
# --- 3) loop-out: rider steps off, bike+kit falls back from its own balance point until the rack end hits the ground
m=bike[0]+kit[0]; x=(bike[0]*bike[1]+kit[0]*kit[1])/m; y=(bike[0]*bike[2]+kit[0]*kit[2])/m
th0=np.arctan2(x,y)
rx,ry=-250,339+470             # rack rear end (mm, from rear contact patch)
th_hit=np.arctan2(ry,-rx)       # pitch where the rack end touches the ground
h=lambda th: x*np.sin(th)+y*np.cos(th)
E=m*g*(h(th0)-h(th_hit))/1000
r=np.hypot(x,y)/1000; I=m*r*r+2.0
w=np.sqrt(2*E/I); rr=np.hypot(rx,ry)/1000; v=w*rr; meff=I/rr**2
loop={}
for name,d in [('bare steel (5 mm give)',0.005),('rubber bumper 25 mm',0.025)]:
    a=v*v/(2*d); F=meff*a
    M=F*50/2                      # rail end sticks out 50 mm past the rear strut, 2 rails
    loop[name]=dict(hit_angle_deg=round(np.degrees(th_hit)),impact_speed_ms=round(v,2),peak_g=round(a/g,1),
                    force_N=round(F),rail_MPa=round(M/464),battery_N=round(0.65*a))
res['loopout']=loop
res['bike_alone_balance_deg']=round(np.degrees(th0),1)
json.dump(res,open('wheelie_results.json','w'))
for k,v in res.items():
    if isinstance(v,dict) and 'trace' in v: v=dict((a,b) for a,b in v.items() if a!='trace')
    print(k,v)
