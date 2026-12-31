"""Minimal Pro Micro + MX hot-swap wake button case. Units: mm.
x runs along the board (USB end at 0), y across it, z up."""
import sys
from pathlib import Path
import trimesh, pyvista as pv
from manifold3d import Manifold as M
ROOT = Path(__file__).resolve().parent.parent
STL, DOCS = ROOT / "case" / "stl", ROOT / "docs"
# ---- measure your board and change these if needed ----
PCB_L, PCB_W, PCB_T = 33.3, 18.0, 1.6
USB_W, USB_H = 9.6, 3.8          # opening; fits Micro-USB and USB-C
FIT   = 0.30                     # gap around the board, per side
PLATE = 14.10                    # switch cutout; raise if switches are too tight
<<<<<<< Updated upstream
LAYER = 0.20                     # sacrificial bridge layer thickness
=======
SKIN  = 0.40                     # sacrificial skin closing the switch holes; must exceed your layer height
PLAY  = 0.20                     # gap around the base's rails, per side
>>>>>>> Stashed changes
# ---- case ----
WALL, FLOOR, STAND = 2.4, 1.4, 1.8            # 2.4 = four lines from a 0.6 nozzle
USB_SKIN = 1.25                  # wall left around the USB opening: two lines
FLEX = 1.5                       # side wall beside the snaps, thinner so it can bend
IL, IW = PCB_L + 2*FIT, PCB_W + 2*FIT
PCB0 = FLOOR + STAND; PCB1 = PCB0 + PCB_T
SOCK = 1.85; PARTS = 2.2         # socket thickness; room above the board
TOP  = PCB1 + PARTS + SOCK + 1.6 + 5.0
DECK = TOP - 6.6                 # underside the sockets sit against
CX   = IL/2; USBZ = PCB1 + 1.4
PINS = [(-3.81, 2.54), (2.54, 5.08)]          # MX pins seen from above

def box(x0,x1,y0,y1,z0,z1): return M.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl(x,y,d,z0,z1): return M.cylinder(z1-z0,d/2,d/2,48).translate([x,y,z0])
def slab(inset,z0,z1,r=2.5):
    x0,x1=-WALL+inset,IL+WALL-inset; h=IW/2+WALL-inset; r=r-inset
    return M.batch_hull([cyl(x,y,2*r,z0,z1) for x in(x0+r,x1-r) for y in(-h+r,h-r)])
def wedge(x0,x1,side,y_in,y_out,z0,z1):       # snap bump with sloped faces
    zm=(z0+z1)/2; e=.01
    a=box(x0,x1,min(side*y_in,side*(y_in+e)),max(side*y_in,side*(y_in+e)),z0,z1)
    b=box(x0+.5,x1-.5,min(side*y_out,side*(y_out-e)),max(side*y_out,side*(y_out-e)),zm-.1,zm+.1)
    return M.batch_hull([a,b])

<<<<<<< Updated upstream
SNAPX=[(17.0,24.0)]; SZ=(1.7,2.9)   # mid-wall, where the shell can flex
SNAP = 0.20                      # how far each bump overlaps the wall
recess = box(-WALL-1,-WALL+.8,-6.25,6.25,USBZ-3.75,USBZ+3.75)   # room for the plug body
=======
SNAPX=[(CX-3.5,CX+3.5)]; SZ=(1.6,3.0)   # mid-wall, where the shell can flex
SNAP = 0.25                      # how far each bump overlaps the wall
SY   = IW/2 + WALL - FLEX        # inner face of the thinner wall
SLOT = (4.0, IL-4.0)             # the thinner wall runs between these x, and up past the deck
SLOTZ = TOP - 2.5
recess = box(-WALL-1,-USB_SKIN,-6.5,6.5,USBZ-4,USBZ+4)   # room for the plug body
>>>>>>> Stashed changes

# ---- top shell ----
top = M.batch_hull([slab(.7,TOP-.01,TOP), slab(0,FLOOR,TOP-.7)])
top -= box(0,IL,-IW/2,IW/2,0,DECK)
for sx in (0,IL-1.5):
    for s in (-1,1):                          # corner ribs hold the board down
        y=sorted([s*IW/2,s*(IW/2-1.1)]); top += box(sx,sx+1.5,*y,PCB1+.2,DECK+.1)
h=PLATE/2; top -= box(CX-h,CX+h,-h,h,TOP-1.5,TOP+1)
top -= M.batch_hull([box(CX-h,CX+h,-h,h,TOP-.41,TOP-.4),   # room for first-layer spread
                     box(CX-h-.4,CX+h+.4,-h-.4,h+.4,TOP,TOP+.01)])
top -= box(CX-7.6,CX+7.6,-7.6,7.6,TOP-5,TOP-1.49)
zt=TOP-5-SKIN                                 # holes stop short of the pocket: drill through
top -= cyl(CX,0,4.4,DECK-1,zt)
for x in(-5.08,5.08): top -= cyl(CX+x,0,2.2,DECK-1,zt)
for x,y in PINS: top -= cyl(CX+x,y,3.4,DECK-1,zt)
top -= M.batch_hull([cyl(CX-5.08,0,1.3,DECK-1,zt), cyl(CX+PINS[0][0],PINS[0][1],1.3,DECK-1,zt)])   # no sliver between these two
for s in(-1,1): top -= box(*SLOT,*sorted([s*(IW/2-.01),s*SY]),0,SLOTZ)   # lets the side walls bend
top -= box(-WALL-1,.01,-USB_W/2,USB_W/2,0,USBZ+USB_H/2) + recess
<<<<<<< Updated upstream
top -= box(-WALL-1,-WALL+.8,-6.25,6.25,0,USBZ)   # recess runs to the edge: no ledge to support
=======
top -= box(-WALL-1,-USB_SKIN,-6.5,6.5,0,USBZ)   # recess runs to the edge: no ledge to support
>>>>>>> Stashed changes
for a,b in SNAPX:
    for s in(-1,1): top -= wedge(a-.3,b+.3,s,SY-.05,SY+SNAP+.25,SZ[0]-.15,SZ[1]+.15)
top -= box(IL-.01,IL+WALL+1,-4,4,FLOOR-1,FLOOR+1)   # pry slot

# ---- base ----
base = M.batch_hull([slab(.4,0,.01), slab(0,.4,FLOOR)]); g=PLAY
for a,b in ((g,7.5),(IL-7.5,IL-g)):
    for s in(-1,1):
        y=sorted([s*(IW/2-g),s*(IW/2-1.75)]); base += box(a,b,*y,FLOOR-.1,PCB0)
for a,b in SNAPX:
    for s in(-1,1):
<<<<<<< Updated upstream
        y=sorted([s*(IW/2-g),s*(IW/2-1.75)]); base += box(a-.5,b+.5,*y,FLOOR-.1,PCB0-.2)
        base += wedge(a,b,s,IW/2-g-.05,IW/2+SNAP,*SZ)
base += box(-WALL,0,-USB_W/2+g,USB_W/2-g,FLOOR-.1,USBZ-USB_H/2) - recess
=======
        y=sorted([s*(SY-g),s*(IW/2-1.75)]); base += box(a-.5,b+.5,*y,FLOOR-.1,PCB0-.1)
        base += wedge(a,b,s,SY-g-.05,SY+SNAP,*SZ)
base += box(-USB_SKIN,0,-USB_W/2+g,USB_W/2-g,FLOOR-.1,USBZ-USB_H/2) - recess
>>>>>>> Stashed changes

# ---- stand-ins, for checking only ----
pcb = box(FIT,FIT+PCB_L,-PCB_W/2,PCB_W/2,PCB0,PCB1)
usb = box(-1.0,5.5,-4,4,PCB1,PCB1+2.8); chips = box(9,28,-5,5,PCB1,PCB1+1.3)
sw_low = box(CX-6.98,CX+6.98,-6.98,6.98,TOP-5,TOP)+cyl(CX,0,4,TOP-8.3,TOP-5)
for x in(-5.08,5.08): sw_low += cyl(CX+x,0,1.75,TOP-8.0,TOP-5)
for x,y in PINS: sw_low += cyl(CX+x,y,1.5,TOP-8.3,TOP-5)
sock = box(CX-8.4,CX+7.1,.6,7.3,DECK-SOCK,DECK)
for x,y in PINS: sock += cyl(CX+x,y,3.0,DECK,DECK+1.3)
sock_body = box(CX-8.4,CX+7.1,.6,7.3,DECK-SOCK,DECK)
drilled = top - box(CX-7,CX+7,-7,7,zt-.001,TOP-5+.001)
bad=0
def chk(n,a,b,lim=.02):
    global bad; v=(a^b).volume(); bad+=v>lim; print(f"{'ok ' if v<=lim else 'BAD'} {n}: {v:.3f} mm3")
for n,o in(("board",pcb),("usb",usb),("chips",chips),("switch",sw_low),("socket",sock)): chk("top vs "+n,drilled,o)
for n,o in(("board",pcb),("usb",usb),("top",top)): chk("base vs "+n,base,o)
for n,o in(("board",pcb),("usb",usb),("chips",chips)):
    chk("socket vs "+n,sock,o); chk("switch pins vs "+n,sw_low,o)
# slide the base in from below: only the snap bumps may touch, and only by SNAP
snaps=M()
for a,b in SNAPX:
<<<<<<< Updated upstream
    for s in(-1,1): snaps += box(a-.1,b+.1,*sorted([s*(IW/2-.2),s*(IW/2+1)]),SZ[0]-.1,SZ[1]+.1)
=======
    for s in(-1,1): snaps += box(a-.1,b+.1,*sorted([s*(SY-g-.06),s*(SY+1)]),SZ[0]-.1,SZ[1]+.1)
>>>>>>> Stashed changes
rigid=base-snaps; worst=0
for i in range(0,31):
    d=[0,0,-i*.2]; worst=max(worst,(rigid.translate(d)^top).volume())
    for n,o in(("board",pcb),("usb",usb)): worst=max(worst,(o.translate(d)^top).volume())
bad+=worst>.02; print(f"{'ok ' if worst<=.02 else 'BAD'} assembly path, apart from snaps: {worst:.3f} mm3")
pull=(base.translate([0,0,-.6])^top).volume(); bad+=pull<=.05
print(f"{'ok ' if pull>.05 else 'BAD'} snaps hold when pulled: {pull:.2f} mm3 engaged")
for n,m in(("top",top),("base",base)):
    parts=len(m.decompose()); bad+=parts!=1; bb=m.bounding_box()
    print(n,"pieces",parts,"size",[round(bb[i+3]-bb[i],2) for i in range(3)],"volume cm3",round(m.volume()/1000,2))
bb=(top+base).bounding_box(); print("assembled",[round(bb[i+3]-bb[i],2) for i in range(3)])
# a quick test of the switch cutout, socket holes and skin, cut from the top
test = top ^ box(CX-9.6,CX+9.6,-20,20,DECK,TOP)
def tm(m):
    q=m.to_mesh(); return trimesh.Trimesh(q.vert_properties[:,:3],q.tri_verts)
for n,m in(("top",top.rotate([180,0,0]).translate([0,0,TOP])),("base",base),
            ("switch_test",test.rotate([180,0,0]).translate([0,0,TOP]))):
    t=tm(m); t.export(f"{STL}/wake_{n}.stl"); r=trimesh.load(f"{STL}/wake_{n}.stl")
    bad+=not r.is_watertight; print(n,"watertight",r.is_watertight,"min z",round(float(r.bounds[0][2]),3))
# ---- preview ----
def P(m): return pv.wrap(tm(m))
p=pv.Plotter(off_screen=True,shape=(1,3),window_size=(1950,750)); kw=dict(split_sharp_edges=True,smooth_shading=False)
cap=M.batch_hull([box(CX-9,CX+9,-9,9,TOP+6.5,TOP+6.6),box(CX-6.5,CX+6.5,-6.5,6.5,TOP+14,TOP+14.1)])
swt=box(CX-7.8,CX+7.8,-7.8,7.8,TOP,TOP+6.6)
up=sw_low+swt
def scene(i,title,items,cam):
    p.subplot(0,i); p.add_text(title,font_size=12,color="black"); p.set_background("white")
    for m,c in items:
        p.add_mesh(P(m),color=c); p.add_mesh(P(m).extract_feature_edges(30),color="black",line_width=1)
    p.camera_position=[cam,(CX,0,9),(0,0,1)]; p.reset_camera()
scene(0,"Assembled",[(top,"#e8a33d"),(base,"#555555"),(swt,"#333333"),(cap,"#dddddd"),(usb,"#aaaaaa")],(-60,-60,55))
cut=box(-50,90,0,60,-50,90)
scene(1,"Cutaway",[(drilled^cut,"#e8a33d"),(base^cut,"#777777"),(pcb^cut,"#2b7a3b"),(usb^cut,"#aaaaaa"),(chips^cut,"#222222"),(up^cut,"#8b5a2b"),(sock_body^cut,"#3b6fb5")],(CX,-90,14))
scene(2,"Underside of top (sockets go here)",[(top,"#e8a33d")],(-35,-45,-70))
p.screenshot(str(DOCS / "preview.png")); print("PROBLEMS" if bad else "ALL CHECKS PASSED")
sys.exit(bool(bad))
