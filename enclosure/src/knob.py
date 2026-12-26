"""Knurled press-fit knob for Alps EC11E18244A5 (6 mm D-shaft, flat 1.5 deep, 10 mm long).
Rev2: eased press fit vs the Oct 24 original (RIB_H 0.25->0.15, FLAT_FIT 1.40->1.45).
Outside shape, knurl, indicator, and bore depth are unchanged.
Modelled with knob axis = Z, bore opening at Z=0 (knob bottom), top face at Z=KNOB_H.
Print upside down: top face on bed, bore opens upward, no supports."""
import math, os, cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))

# --- shaft (from EC11E18244A5_alps.step, verified) ---
SHAFT_D      = 6.0
SHAFT_FLAT   = 1.5      # flat at 1.5 mm from axis (4.5 mm across flat)
FLAT_LEN     = 10.0     # flat length from tip
# --- knob ---
KNOB_D       = 20.0     # over knurl crests
KNOB_H       = 15.0
KNURL_N      = 36
KNURL_DEPTH  = 0.7
TOP_CHAMFER  = 0.8
BOT_CHAMFER  = 0.5
# --- bore / press fit ---
BORE_DEPTH   = 11.6     # shaft tip bottoms here -> sets knob height above panel
BORE_D       = 6.10     # round bore, clearance; grip comes from ribs + flat
FLAT_FIT     = 1.45     # bore flat distance from axis (shaft 1.5 -> 0.05 interference)
RIB_N        = 3
RIB_H        = 0.15     # crush rib height (bore radius 3.05 -> 2.90, 0.10 interference on shaft r3.0)
RIB_W        = 0.8
LEAD_IN      = 0.6      # entry chamfer
# --- indicator line on top ---
IND_W, IND_DEPTH, IND_R0, IND_R1 = 0.8, 0.4, 3.5, 8.6

def knob():
    r_out = KNOB_D/2; r_in = r_out - KNURL_DEPTH
    pts = []
    for i in range(KNURL_N):
        a0 = 2*math.pi*i/KNURL_N; da = 2*math.pi/KNURL_N
        for f, r in ((0.0, r_in), (0.25, r_out), (0.5, r_out), (0.75, r_in)):
            a = a0 + f*da; pts.append((r*math.cos(a), r*math.sin(a)))
    k = cq.Workplane("XY").polyline(pts).close().extrude(KNOB_H)
    # chamfers via cone intersection (robust on knurl)
    rev = (cq.Workplane("XZ").polyline([(0,0),(r_out-BOT_CHAMFER,0),(r_out+0.01,BOT_CHAMFER+0.01),
           (r_out+0.01,KNOB_H-TOP_CHAMFER-0.01),(r_out-TOP_CHAMFER,KNOB_H),(0,KNOB_H)]).close().revolve(360,(0,0,0),(0,1,0)))
    k = k.intersect(rev)
    # bore: D profile
    bore = (cq.Workplane("XY").circle(BORE_D/2).extrude(BORE_DEPTH)
            .cut(cq.Workplane("XY").workplane(offset=BORE_DEPTH-FLAT_LEN).center(0, FLAT_FIT+5).rect(20,10).extrude(FLAT_LEN+1)))
    k = k.cut(bore)
    # crush ribs (on round side, away from flat)
    for i in range(RIB_N):
        a = -90 + (i-1)*70
        rib = (cq.Workplane("XY").center(0, 0).rect(RIB_W, 2*RIB_H).extrude(BORE_DEPTH - LEAD_IN - 0.3)
               .translate((0, -(BORE_D/2), LEAD_IN + 0.3)).rotate((0,0,0),(0,0,1), a+90))
        k = k.union(rib)
    k = k.cut(cq.Workplane("XY").add(cq.Solid.makeCone(BORE_D/2+LEAD_IN, BORE_D/2, LEAD_IN, cq.Vector(0,0,-0.001))))
    # indicator groove on top, over the flat direction (+Y)
    k = k.cut(cq.Workplane("XY").workplane(offset=KNOB_H-IND_DEPTH).center(0,(IND_R0+IND_R1)/2)
              .rect(IND_W, IND_R1-IND_R0).extrude(1))
    return k

if __name__ == "__main__":
    k = knob()
    cq.exporters.export(k, os.path.join(HERE, "knob.step"))
    cq.exporters.export(k, os.path.join(HERE, "knob.stl"), tolerance=0.02)
    print("volume mm3", round(k.val().Volume(),1), "valid", k.val().isValid())
