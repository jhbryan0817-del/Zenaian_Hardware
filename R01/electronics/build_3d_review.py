"""Build a named 3D placement assembly from the R01 .brd and Fusion STEP.

Run with Python 3.12 and cadquery-ocp-novtk 8.0.1.1.0 from any directory.
The result uses the mechanical assembly datum. Vendor parts are envelopes.
"""
from pathlib import Path
import xml.etree.ElementTree as ET
from OCP.gp import gp_Pnt
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox,BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.gp import gp_Ax2,gp_Dir
from OCP.TCollection import TCollection_ExtendedString as ES
from OCP.TDocStd import TDocStd_Document
from OCP.TDataStd import TDataStd_Name
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.STEPControl import STEPControl_Reader, STEPControl_AsIs
from OCP.STEPCAFControl import STEPCAFControl_Writer
from OCP.TopoDS import TopoDS_Iterator
from OCP.TopLoc import TopLoc_Location
from OCP.IFSelect import IFSelect_ReturnStatus
from OCP.BRepCheck import BRepCheck_Analyzer

here=Path(__file__).resolve().parent
brd=ET.parse(here/"ZHO-201-R01.brd").getroot()
packages={p.get("name"):p for p in brd.findall(".//packages/package")}
def box(x,y,z,w,h,d):return BRepPrimAPI_MakeBox(gp_Pnt(x,y,z),w,h,d).Shape()
def cyl(x,y,z,r,h):return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,z),gp_Dir(0,0,1)),r,h).Shape()
def drill(body,x,y,d):return BRepAlgoAPI_Cut(body,cyl(x,y,6,d/2,4)).Shape()
reader=STEPControl_Reader()
assert reader.ReadFile(str(here.parent/"mechanical/ZHO-100-R01.step"))==IFSelect_ReturnStatus.IFSelect_RetDone
reader.TransferRoots();iterator=TopoDS_Iterator(reader.OneShape());old=[]
while iterator.More():old.append(iterator.Value());iterator.Next()
assert len(old)==12, "Unexpected source STEP hierarchy; inspect before remapping."
board=old[2];components=[];pcbtop=8.6
for el in brd.findall(".//elements/element"):
    name,k=el.get("name"),el.get("package");x,y=float(el.get("x"))-27,float(el.get("y"))-18
    for pad in packages[k].findall("pad"):
        board=drill(board,x+float(pad.get("x")),y+float(pad.get("y")),float(pad.get("drill")))
    if k in ["C0805","R0805","PPTC1812"]:
        w,h,d={"C0805":(2,1.25,1.4),"R0805":(2,1.25,.65),"PPTC1812":(4.8,3.4,1.5)}[k]
        components.append((name+" envelope "+k,box(x-w/2,y-h/2,pcbtop,w,h,d)))
    elif k=="DO41-P10":
        components.append((name+" DO41 envelope",box(x+2.43,y-1.35,pcbtop,5.3,2.7,2.7)))
    elif k=="XIAO-2X7":
        components.append(("U1 factory camera stack envelope",old[4]))
        for side in [-1,1]:
            components.append(("U1 header spacer envelope "+str(side),box(x+side*7.62-1.15,y-8.82,pcbtop,2.3,17.64,3.0)))
assert BRepCheck_Analyzer(board).IsValid()
components.insert(0,("ZHO-201 drilled carrier",board))
def save(items,path,title):
    doc=TDocStd_Document(ES("BinXCAF"));tool=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main());a=tool.NewShape()
    TDataStd_Name.Set_s(a,ES(title))
    for name,shape in items:
        part=tool.AddShape(shape,False);TDataStd_Name.Set_s(part,ES(name));occ=tool.AddComponent(a,part,TopLoc_Location())
        TDataStd_Name.Set_s(occ,ES(name))
    tool.UpdateAssemblies();wr=STEPCAFControl_Writer();wr.SetNameMode(True)
    assert wr.Transfer(doc,STEPControl_AsIs)
    assert wr.Write(str(path))==IFSelect_ReturnStatus.IFSelect_RetDone
save(components,here/"ZHO-202-PCBA-R01.step","R01 carrier populated placement reference")
names=["Rear housing","Faceplate",None,"Independent stand",None,"Flex antenna reserve","Power lamp","Capture lamp","Disable toggle","Arm button","USB interface reserve","Simplified lid screws"]
integrated=[(name,solid) for name,solid in zip(names,old) if name]+components
save(integrated,here.parent/"mechanical/ZHO-110-integration-R01.step","R01 mechanical and routed carrier placement review")
