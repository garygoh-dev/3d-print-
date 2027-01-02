"""Wire 01 | Open front housing for a Rituals-style car freshener.
All dimensions in mm. Front on bed, positive Z toward the vent.
Run with CadQuery 2.7 and trimesh. No third-party geometry is needed.
"""
from pathlib import Path
import cadquery as cq
import numpy as np
import trimesh as tm
import math, time, sys

# Body and air passages
L,H,D = 89.0,31.0,15.04
radius, rim = 8.8,1.90
rib_pitch, rib_width, rib_z = 3.80,1.46,2.08
sweep=3.95
screen_under,screen_top=3.84,4.80
seat=10.88
cradle_min,cradle_max=-31.65,35.45
inside=7.45
outside=9.40
guide=9.63
# The grille is held at the side rails. Increase crest and guide if too tight.
crest=8.24
arm=1.25
arm_centres=(-16.15,15.10)
arm_width=4.60
hook_z=13.56
# Rear pockets for the actual grille's spring and foil-slot end
relief=41.34
ear_x1,ear_x2,ear_y=27.40,37.30,11.33
start=time.time()
def clock(*a):
    print(round(time.time()-start,2), *a,flush=True)
def block(xl,xr,yl,yr,z0,z1,R=0):
    b=cq.Workplane('XY').box(xr-xl,yr-yl,z1-z0).translate(((xl+xr)*.5,(yl+yr)*.5,(z0+z1)*.5))
    if R: b=b.edges('|Z').fillet(R)
    return b.val()
def rr(l,h,z0,z1,r):
    return block(-l/2,l/2,-h/2,h/2,z0,z1,r)
def wp(s):
    return cq.Workplane(obj=s)
def pair(s):
    return [s,s.mirror('XZ')]
def fuse(ss):
    return ss[0].fuse(*ss[1:]).clean() if len(ss)>1 else ss[0]
def store(s,name,step=False):
    s=s.clean()
    clock(name,'valid',s.isValid(),'solids',len(s.Solids()),'mm3',round(s.Volume(),3))
    assert len(s.Solids())==1 and s.isValid()
    if step: cq.exporters.export(s,name+'.step')
    s.exportStl(name+'.stl',tolerance=.010,angularTolerance=.12,relative=False)
    m=tm.load(name+'.stl')
    print(m,m.extents,m.is_volume,len(m.split(only_watertight=False)),flush=True)
    assert m.is_volume and len(m.split(only_watertight=False))==1
def outline(i,z,thickness):
    # Shorten the two outer pairs of wires to land inside the rounded rim.
    yy={10:14.04,9:14.17}.get(abs(i),14.50)
    mid=rib_pitch*i
    # The cubic starts and ends tangent to a vertical. Its outer pairs fan out.
    d=sweep*min(1.,(11-abs(i))/3.3)
    l=mid-thickness/2
    r=mid+thickness/2
    return (cq.Workplane('XY',origin=(0,0,z)).moveTo(l-d,-yy)
        .bezier([(l-d,-yy/3),(l+d,yy/3),(l+d,yy)],includeCurrent=True)
        .lineTo(r+d,yy)
        .bezier([(r+d,yy/3),(r-d,-yy/3),(r-d,-yy)],includeCurrent=True).close().val())
def wire(i,z0,z1,thickness=rib_width):
    if z0>0:
        return cq.Solid.extrudeLinear(outline(i,z0,thickness),[],(0,0,z1-z0))
    # A narrow bevel on the leading edges gives the grille a round-wire highlight.
    return cq.Solid.makeLoft([outline(i,z,thickness-t) for z,t in
                             ((0,.46),(.22,0),(z1,0))],ruled=True)
def make_frame():
    outer=rr(L,H,0,D,radius)
    inner=rr(L-2*rim,H-2*rim,-1,D+1,radius-rim)
    f=outer.cut(inner)
    f=wp(f).faces('>Z').edges().fillet(.64).val()
    f=wp(f).faces('<Z').edges().chamfer(.33).val()
    bars=[wire(i,0,rib_z) for i in range(-10,11)]
    f=f.fuse(*bars).clean()
    clock('grille',f.isValid(),len(f.Solids()),len(wp(f).faces('<Z').val().innerWires()))
    assert len(wp(f).faces('<Z').val().innerWires())==22
    return f
def tray():
    # Raised bed for the sealed refill. Open channels under the bed feed face slots.
    # Every second face rib is continued as a hidden web, max bridge about 6.5 mm.
    limiter=block(cradle_min+.12,cradle_max-.12,-outside+.15,outside-.15,0,8,1.)
    extra=[wire(i,rib_z-.38,screen_under+.32,rib_width-.08) for i in range(-8,10,2)]
    extra.extend(wire(i,rib_z-.38,screen_under+.32,rib_width-.08) for i in (-7,9))
    feet=cq.Compound.makeCompound(extra).intersect(limiter)
    # Refill tray is offset to the foil outlet; enough space at the other end for spring.
    sunken=block(-30.16,34.05,-inside,inside,screen_top,seat+1,1.55)
    rails=block(cradle_min,cradle_max,-outside,outside,screen_under,seat,1.1).cut(sunken)
    # Short chamfer on the inside edge of the ledge
    rails=wp(rails).faces('>Z').edges().chamfer(.23).val()
    # Isolation around the long-edge flexures
    for x in arm_centres:
        for c in pair(block(x-arm_width/2-.8,x+arm_width/2+.8,8.65,12,screen_under-.5,seat+1,.65)):
            rails=rails.cut(c)
    # A narrow sill across each end anchors the first bridging layer.
    sills=[block(x-.72,x+.72,-8.97,8.97,1.92,screen_under+.32,.38)
           for x in (cradle_min+.79,cradle_max-.79)]
    return rails.fuse(feet,*sills).clean()
def flexure(x):
    # A small base taper supports the flexure between adjacent face wires.
    # Inclined undercut and sloped entry are printable in the given orientation.
    z=hook_z
    a=guide
    pts=[(8.15,1.65),(14.15,1.65),(14.15,2.64),(12.32,2.64),(a+arm,4.05),
         (a+arm,D-.24),(a+arm-.24,D),(a-.04,D),
         (crest,z+.15),(crest,z-.03),(a,z-.95),(a,4.05),(8.15,2.58)]
    b=cq.Workplane('YZ',origin=(x-arm_width/2,0,0)).polyline(pts).close().extrude(arm_width)
    # Ease the cantilever root and the edge that bears on the grille.
    for near,rad in [((x,a,4.05),.58),((x,a+arm,4.05),.58),((x,crest,z+.15),.13),((x,crest,z-.03),.13)]:
        b=b.edges(cq.selectors.NearestToPointSelector(near)).fillet(rad)
    return b.val()
def ends():
    # A deep clearance well for the original spring and offset ear slots.
    # Walls terminate below the clip so that it is accessible for removal.
    env=rr(L-1.4,H-1.4,0,D-.94,radius-.70)
    out=[]
    for side in (-1,1):
        off=28.2 if side==1 else 30.3
        shape=block(off,44.30,-14.6,14.6,1.78,D-.94)
        # Separate well from the main cartridge tray. Keep the wall beneath the fixed tongue.
        lower=block(off-3.5,relief,-guide,guide,1.4,D,2.05)
        e=shape.cut(lower)
        # Plate ears. Their support starts at the same height as the cartridge ledge.
        if side==1:
            e=e.cut(block(ear_x1,ear_x2,-ear_y,ear_y,seat,D,.48))
        else:
            # clearance for depression of the spring
            e=e.cut(block(38.6,42.25,-5.2,5.2,8.0,D,1.05))
        # relieve the inner stop above the tray to clear the grille corners
        e=e.intersect(env)

        if side<0: e=e.mirror('YZ')
        out.append(e)
    return out
def build(f=None):
    if f is None: f=make_frame()
    t=tray()
    clock('tray',t.isValid())
    e=ends()
    arms=[arm for x in arm_centres for arm in pair(flexure(x))]
    clock('joining')
    result=f.fuse(t,*e,*arms).clean()
    return result
if __name__=='__main__':
    f=make_frame()
    store(build(f),'Wire-01',True)
    # Give the thicker grille stack extra height. Preserve the full refill well.
    D, hook_z = 15.68, 14.20
    store(build(make_frame()),'Wire-02',True)
