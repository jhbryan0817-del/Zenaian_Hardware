"""Build the R02 reference-model fit study.

Usage: python build_optical_revision.py PATH_TO_SEEED_STEP PATH_TO_POLOLU_STEP
The original manufacturer download links and archived revision are in README.
Requires cadquery-ocp-novtk 8.0.1.1.0 and the sibling R01 directory.
"""
import sys
from pathlib import Path
from itertools import combinations
from OCP.STEPControl import STEPControl_Reader, STEPControl_Writer, STEPControl_AsIs
from OCP.STEPCAFControl import STEPCAFControl_Writer
from OCP.IFSelect import IFSelect_ReturnStatus as Status
from OCP.TopoDS import TopoDS_Iterator
from OCP.gp import gp_Trsf,gp_Vec,gp_Pnt,gp_Dir,gp_Ax2
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse,BRepAlgoAPI_Cut,BRepAlgoAPI_Common
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString as S
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDataStd import TDataStd_Name
from OCP.TopLoc import TopLoc_Location

here=Path(__file__).resolve().parent
def read(path):
    reader=STEPControl_Reader();assert reader.ReadFile(str(path))==Status.IFSelect_RetDone
    reader.TransferRoots();return reader.OneShape()
def cylinder(x,y,r):return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,29),gp_Dir(0,0,1)),r,3).Shape()
def move(s,x,y,z):
    t=gp_Trsf();t.SetTranslation(gp_Vec(x,y,z));return BRepBuilderAPI_Transform(s,t,True).Shape()
def volume(s):
    g=GProp_GProps();BRepGProp.VolumeProperties_s(s,g);return g.Mass()
def bound(s):
    b=Bnd_Box();BRepBndLib.AddOptimal_s(s,b,False,False);return b
def main(seeed,pololu):
    assembly=read(here.parent/"R01/mechanical/ZHO-110-integration-R01.step")
    it=TopoDS_Iterator(assembly);solids=[]
    while it.More():solids.append(it.Value());it.Next()
    names=["Housing","R02 faceplate","Bench stand","Antenna reserve","Power lamp","R02 capture lamp","Power toggle","Arm switch","Pololu 2586 reference STEP","Lid screws","Drilled PCB","F1","D1","Seeed Sense v24 manufacturer reference","Header A","Header B","R1","R2","C1","C2","R3"]
    assert len(solids)==len(names)
    plate=solids[1];initial=volume(plate)
    # Refill exactly the two old cylindrical bores, then machine new centres.
    plate=BRepAlgoAPI_Fuse(plate,cylinder(0,0,8)).Shape()
    plate=BRepAlgoAPI_Fuse(plate,cylinder(-10,14,1.6)).Shape()
    plate=BRepAlgoAPI_Cut(plate,cylinder(-.639,7.009,10)).Shape()
    plate=BRepAlgoAPI_Cut(plate,cylinder(-12,16,1.6)).Shape()
    clean=ShapeUpgrade_UnifySameDomain(plate,True,True,False);clean.Build();plate=clean.Shape()
    assert BRepCheck_Analyzer(plate).IsValid()
    import math
    assert abs(initial-volume(plate)-math.pi*(100-64)*3)<.02
    solids[1]=plate;solids[5]=move(solids[5],-2,2,0)
    # Vendor axes (Z, X, Y) map to housing (X, Y, Z). The header
    # midpoint is (1.741, *, -6.111); seat the -0.25 underside at Z11.6.
    align=gp_Trsf();align.SetValues(0,0,1,6.111,1,0,0,-1.741,0,1,0,11.85)
    solids[13]=BRepBuilderAPI_Transform(read(seeed),align,True).Shape()
    solids[8]=move(read(pololu),44,18,18)
    w=STEPControl_Writer();w.Transfer(plate,STEPControl_AsIs);assert w.Write(str(here/"ZHO-102-faceplate-R02.step"))==Status.IFSelect_RetDone
    doc=TDocStd_Document(S("BinXCAF"));tool=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main());a=tool.NewShape();TDataStd_Name.Set_s(a,S("ZHO-110 reference optics R02"))
    boxes=[]
    for name,shape in zip(names,solids):
        p=tool.AddShape(shape,False);TDataStd_Name.Set_s(p,S(name));inst=tool.AddComponent(a,p,TopLoc_Location());TDataStd_Name.Set_s(inst,S(name));boxes.append(bound(shape))
    tool.UpdateAssemblies();w=STEPCAFControl_Writer();w.SetNameMode(True);assert w.Transfer(doc,STEPControl_AsIs)
    assert w.Write(str(here/"ZHO-110-integrated-R02.step"))==Status.IFSelect_RetDone
    for i,j in combinations(range(len(names)),2):
        if boxes[i].IsOut(boxes[j]):continue
        overlap=volume(BRepAlgoAPI_Common(solids[i],solids[j]).Shape())
        if overlap>.001:print(names[i],"/",names[j],round(overlap,4),"mm3")
if __name__=="__main__":main(*sys.argv[1:])
