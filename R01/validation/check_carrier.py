"""Independent 2-layer copper and connectivity screen. Python 3 standard library.

Handles the circular PTH, rectangular top SMD, line traces and NPTH used by R01.
Rejects unsupported routed geometry. This check excludes mask, silk, thermal,
current capacity, footprint tolerances and Fusion ERC/DRC.
"""
from pathlib import Path
from itertools import combinations
from collections import defaultdict
import math
import xml.etree.ElementTree as ET
BASE = Path(__file__).resolve().parents[1] / "electronics"
def xy(el,k=""):
    return tuple(round(float(el.get(a+k)),5) for a in ("x","y"))
def segment_dist(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy))) if a!=b else 0
    return math.dist(p,(a[0]+t*dx,a[1]+t*dy))
def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def dseg(a,b,c,d):
    if cross(a,b,c)*cross(a,b,d)<0 and cross(c,d,a)*cross(c,d,b)<0:return 0
    return min(segment_dist(a,c,d),segment_dist(b,c,d),segment_dist(c,a,b),segment_dist(d,a,b))
def edges(p):
    return [(p[i],p[(i+1)%len(p)]) for i in range(len(p))]
def inside(p,poly):
    return len(poly)==4 and min(t[0] for t in poly)<=p[0]<=max(t[0] for t in poly) and min(t[1] for t in poly)<=p[1]<=max(t[1] for t in poly)
def clearance(a,b):
    p,pr=a;q,qr=b
    if inside(p[0],q) or inside(q[0],p):return -pr-qr
    return min(dseg(*s,*t) for s in edges(p) for t in edges(q))-pr-qr
def check():
    b=ET.parse(BASE/"ZHO-201-R01.brd").getroot()
    s=ET.parse(BASE/"ZHO-201-R01.sch").getroot()
    pkgs={p.get("name"):p for p in b.findall(".//packages/package")}
    schematic={n.get("name"):{(p.get("part"),p.get("pin")) for p in n.findall(".//pinref")} for n in s.findall(".//nets/net")}
    layout={n.get("name"):{(p.get("element"),p.get("pad")) for p in n.findall("contactref")} for n in b.findall(".//signals/signal")}
    assert schematic==layout, "Schematic and PCB pin membership differ"
    ns={p:net for net,ps in layout.items() for p in ps}
    shapes=[]
    for el in b.findall(".//board/elements/element"):
        assert el.get("rot","R0")=="R0"
        ex,ey=xy(el)
        for p in pkgs[el.get("package")]:
            if p.tag not in ["pad","smd"]:continue
            name=(el.get("name"),p.get("name"))
            x,y=xy(p);x+=ex;y+=ey
            if p.tag=="pad":
                assert p.get("shape")=="round"
                shape=([(x,y)],float(p.get("diameter"))/2);layers={1,16}
            else:
                w,h=float(p.get("dx"))/2,float(p.get("dy"))/2
                shape=([(x-w,y-h),(x+w,y-h),(x+w,y+h),(x-w,y+h)],0);layers={1}
            shapes.append((".".join(name),ns.get(name,"NC/"+".".join(name)),layers,shape))
    for net in b.findall(".//signals/signal"):
        for i,w in enumerate(net):
            if w.tag=="contactref":continue
            assert w.tag=="wire" and w.get("curve","0")=="0"
            shapes.append((net.get("name")+"/"+str(i),net.get("name"),{int(w.get("layer"))},([xy(w,"1"),xy(w,"2")],float(w.get("width"))/2)))
    for i,h in enumerate(b.findall(".//board/plain/hole")):
        shapes.append(("NPTH"+str(i),"HOLE"+str(i),{1,16},([xy(h)],float(h.get("drill"))/2)))
    graph=defaultdict(set);problems=[];smallest=100
    for a,c in combinations(shapes,2):
        if not a[2]&c[2]:continue
        gap=clearance(a[3],c[3])
        if a[1]==c[1]:
            if gap<.00001:graph[a[0]].add(c[0]);graph[c[0]].add(a[0])
        else:
            target=.5 if a[0].startswith("NPTH") or c[0].startswith("NPTH") else .25
            smallest=min(smallest,gap)
            if gap<target-1e-5:problems.append(f"{a[0]} to {c[0]}: {gap:.3f} mm")
    for name,net,ls,(pts,r) in shapes:
        if name.startswith("NPTH"):continue
        if min(min(x,54-x,y,36-y)-r for x,y in pts)<.5:problems.append(name+" to board edge")
    for net,ps in layout.items():
        required={t[0] for t in shapes if t[1]==net}
        seen=set();queue=[next(iter(required))]
        while queue:
            t=queue.pop()
            if t not in seen:seen.add(t);queue.extend(graph[t]-seen)
        if required-seen:problems.append(net+" islands "+str(sorted(required-seen)))
    print(f"{len(layout)} named nets; {len(ns)} assigned contacts; schematic and board agree.")
    print(f"Minimum unlike-net copper / hole gap screened: {smallest:.3f} mm.")
    print("Issues:",len(problems));print("\n".join(problems))
    return bool(problems)
if __name__=="__main__":raise SystemExit(check())
