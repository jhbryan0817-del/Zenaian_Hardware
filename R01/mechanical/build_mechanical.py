"""Zenaian R01. Run in Fusion. Set EXPORT_DIR to an existing output directory.

The global datum is the centre of the rear housing face. +Z looks at the
display and +Y points up. Vendor envelopes and fasteners are provisional.
"""
import adsk.core
import adsk.fusion

EXPORT_DIR = ""  # Empty leaves the new, editable document open.
P = adsk.core.Point3D.create
V = adsk.core.ValueInput.createByString
F = adsk.fusion.FeatureOperations
O = adsk.fusion.DimensionOrientations


def run(_context):
    app = adsk.core.Application.get()
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    design = adsk.fusion.Design.cast(app.activeProduct)
    design.designIntent = adsk.fusion.DesignIntentTypes.HybridDesignIntentType
    root = design.rootComponent
    doc.name = "ZHO-100 Observation head R01"
    params = design.userParameters
    definitions = [
        ("caseW", "80 mm", "Housing across X"), ("caseH", "56 mm", "Housing along Y"),
        ("rimZ", "29 mm", "Depth to lid mating face"), ("sideWall", "3 mm", "Min side wall"),
        ("rearWall", "3 mm", "Rear plate thickness"), ("lidT", "3 mm", "Front panel"),
        ("boardW", "54 mm", "Carrier outline"), ("boardH", "36 mm", "Carrier outline"),
        ("boardT", "1.6 mm", "Provisional laminate thickness"), ("standOff", "4 mm", "Integral PCB bosses"),
        ("boardZ", "rearWall + standOff", "PCB underside"), ("stackLift", "3 mm", "Soldered male header spacer estimate"),
        ("stackZ", "boardZ + boardT + stackLift", "Module bottom"), ("opticX", "0 mm", "Optical centre estimate"),
        ("opticY", "0 mm", "Optical centre estimate"), ("lensDia", "16 mm", "Viewing aperture"),
        ("holeX", "boardW / 2 - 3 mm", "Carrier mounting half pitch"),
        ("holeY", "boardH / 2 - 3 mm", "Carrier mounting half pitch"),
        ("lidX", "caseW / 2 - 6 mm", "Lid fastening half pitch"),
        ("lidY", "caseH / 2 - 6 mm", "Lid fastening half pitch"),
        ("portPitch", "22 mm", "Provisional laptop port centre pitch"),
        ("cutterR", "3 mm", "Minimum pocket corner radius target"),
    ]
    for name, expr, desc in definitions:
        params.add(name, V(expr), "mm", desc)
    units = design.unitsManager
    def e(s):
        return units.evaluateExpression(s, "mm")
    def part(name):
        occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        occ.component.name = name
        return occ.component
    def sketch(c, name, z):
        plane = c.xYConstructionPlane
        if z != "0 mm":
            inp = c.constructionPlanes.createInput()
            inp.setByOffset(plane, V(z))
            plane = c.constructionPlanes.add(inp)
            plane.isLightBulbOn = False
        sk = c.sketches.add(plane)
        sk.name = name
        return sk
    def point(x, y):
        return P(e(x), e(y), 0)
    def locate(s, p, x, y):
        origin = s.originPoint
        for axis, expr, orientation in [(0,x,O.HorizontalDimensionOrientation),(1,y,O.VerticalDimensionOrientation)]:
            val = e(expr)
            if abs(val) < 1e-7:
                if p.geometry.distanceTo(origin.geometry) < 1e-7:
                    if axis == 0 and p != origin:
                        s.geometricConstraints.addCoincident(p, origin)
                    continue
                if axis == 0:
                    s.geometricConstraints.addVerticalPoints(p, origin)
                else:
                    s.geometricConstraints.addHorizontalPoints(p, origin)
            else:
                d = s.sketchDimensions.addDistanceDimension(origin,p,orientation,P(p.geometry.x+0.22,p.geometry.y+0.32,0))
                d.parameter.expression = expr if val>0 else "-("+expr+")"
    def extr(c,s,height,op,name):
        profile=s.profiles.item(0)
        inp=c.features.extrudeFeatures.createInput(profile,op)
        inp.setDistanceExtent(False,V(height))
        f=c.features.extrudeFeatures.add(inp)
        f.name=name
        s.isVisible=False
        return f
    def rect(c,name,x,y,w,h,z,d,op=F.NewBodyFeatureOperation):
        s=sketch(c,name+" profile",z)
        a=point(x,y)
        lines=s.sketchCurves.sketchLines.addTwoPointRectangle(a,P(a.x+e(w),a.y+e(h),0))
        first=lines.item(0)
        p1=first.startSketchPoint
        locate(s,p1,x,y)
        for line,orient,length in [(first,O.HorizontalDimensionOrientation,w),(lines.item(1),O.VerticalDimensionOrientation,h)]:
            dim=s.sketchDimensions.addDistanceDimension(line.startSketchPoint,line.endSketchPoint,orient,P(a.x+0.31,a.y-0.46,0))
            dim.parameter.expression=length
        return extr(c,s,d,op,name)
    def round_(c,name,x,y,diam,z,d,op=F.NewBodyFeatureOperation):
        s=sketch(c,name+" profile",z)
        circle=s.sketchCurves.sketchCircles.addByCenterRadius(point(x,y),e(diam)/2)
        locate(s,circle.centerSketchPoint,x,y)
        dim=s.sketchDimensions.addDiameterDimension(circle,P(e(x)+0.4,e(y)+0.4,0))
        dim.parameter.expression=diam
        return extr(c,s,d,op,name)
    cut,join=F.CutFeatureOperation,F.JoinFeatureOperation
    tray=part("ZHO-101 CNC rear housing")
    rect(tray,"Billet","-caseW/2","-caseH/2","caseW","caseH","0 mm","rimZ")
    pocket=rect(tray,"Main cavity","-caseW/2+sideWall","-caseH/2+sideWall","caseW-2*sideWall","caseH-2*sideWall","rimZ","rearWall-rimZ",cut)
    edges=adsk.core.ObjectCollection.create()
    for edge in pocket.bodies.item(0).edges:
        b=edge.boundingBox
        if abs((b.maxPoint.z-b.minPoint.z)-e("rimZ-rearWall")) < 0.0001:
            edges.add(edge)
    fi=tray.features.filletFeatures.createInput()
    fi.edgeSetInputs.addConstantRadiusEdgeSet(edges,V("cutterR"),False)
    tray.features.filletFeatures.add(fi).name="Internal cutter radius"
    lid=part("ZHO-102 CNC camera faceplate")
    rect(lid,"Faceplate","-caseW/2","-caseH/2","caseW","caseH","rimZ","lidT")
    pcb=part("ZHO-201 Carrier substrate placement reference")
    rect(pcb,"Carrier","-boardW/2","-boardH/2","boardW","boardH","boardZ","boardT")
    for sx in ["","-"]:
        for sy in ["","-"]:
            lx,ly=sx+"lidX",sy+"lidY"
            # Cylinders reach the rear floor. Four radial lands intersect the side walls.
            round_(tray,"Lid pillar",lx,ly,"8 mm","rearWall","rimZ-rearWall",join)
            round_(tray,"M2.5 tap pilot",lx,ly,"2.05 mm","rimZ","-8 mm",cut)
            round_(lid,"Lid clearance",lx,ly,"2.8 mm","rimZ","lidT",cut)
            x,y=sx+"holeX",sy+"holeY"
            round_(tray,"Board support",x,y,"6 mm","rearWall","standOff",join)
            round_(tray,"M2 tap pilot",x,y,"1.6 mm","boardZ","-4.5 mm",cut)
            round_(pcb,"NPTH clearance",x,y,"2.4 mm","boardZ","boardT",cut)
    for name,x,y,diam in [("Camera","opticX","opticY","lensDia"),("Power lamp","-20 mm","14 mm","3.2 mm"),("Capture lamp","-10 mm","14 mm","3.2 mm"),("Disable switch","26 mm","2 mm","6.5 mm"),("Arm button","-26 mm","2 mm","7 mm")]:
        round_(lid,name,x,y,diam,"rimZ","lidT",cut)
    rect(tray,"Harness exit at upper rim","12 mm","caseH/2-sideWall-1 mm","6 mm","sideWall+2 mm","rimZ","-6 mm",cut)
    dock=part("ZHO-103 Independent bench stand")
    rect(dock,"Upright","-30 mm","-caseH/2","60 mm","caseH-8 mm","-5 mm","5 mm")
    rect(dock,"Bench foot","-caseW/2","-caseH/2-6 mm","caseW","6 mm","-40 mm","80 mm",join)
    for x in ["-16 mm","16 mm"]:
        round_(dock,"Stand through hole",x,"0 mm","3.4 mm","-5 mm","5 mm",cut)
        round_(tray,"Stand screw clearance",x,"0 mm","3.4 mm","0 mm","rearWall",cut)
    module=part("REF Seeed Sense stack provisional")
    rect(module,"Main and daughter board envelope","-8.9 mm","-10.5 mm","17.8 mm","21 mm","stackZ","9 mm")
    round_(module,"Visible lens envelope","opticX","opticY","8 mm","stackZ+9 mm","6 mm",join)
    antenna=part("REF Flex antenna provisional")
    rect(antenna,"Antenna reserve","-18 mm","-23 mm","36 mm","5 mm","15 mm","1 mm")
    for nm,x,diam in [("Power rail lamp","-20 mm","3 mm"),("Capture lamp","-10 mm","3 mm")]:
        c=part("REF "+nm)
        round_(c,nm,x,"14 mm",diam,"rimZ-2 mm","lidT+3 mm")
    for name,x,w,h,diam in [("Camera power toggle","26 mm","10 mm","13 mm","6 mm"),("Local arm pushbutton","-26 mm","10 mm","10 mm","6 mm")]:
        c=part("REF "+name)
        rect(c,"Switch body",x+"-"+w+"/2","2 mm-"+h+"/2",w,h,"rimZ-12 mm","12 mm")
        round_(c,"Operator",x,"2 mm",diam,"rimZ","lidT+7 mm",join)
    # The USB breakout belongs to the retained supply coupler outside the head.
    c=part("REF USB coupler external")
    rect(c,"Micro-B breakout envelope","44 mm","18 mm","15.24 mm","10.16 mm","18 mm","4 mm")
    hardware=part("REF Lid screws simplified unthreaded")
    for sx in ["","-"]:
        for sy in ["","-"]:
            x,y=sx+"lidX",sy+"lidY"
            round_(hardware,"M2.5 head",x,y,"4.5 mm","rimZ+lidT","2 mm")
            round_(hardware,"M2.5 nominal shank",x,y,"2.5 mm","rimZ+lidT","-8 mm",join)
    ref=part("REF Adjacent port gauge hidden")
    rect(ref,"Laptop side mockup","50 mm","-18 mm","70 mm","24 mm","-10 mm","10 mm")
    for cx in ["64 mm","64 mm + portPitch"]:
        rect(ref,"Port envelope",cx+" - 7 mm","-10 mm","14 mm","6 mm","0 mm","-5 mm",cut)
    root.allOccurrencesByComponent(ref).item(0).isLightBulbOn=False
    app.activeViewport.fit()
    if EXPORT_DIR:
        ex=design.exportManager
        for c,stem in [(tray,"ZHO-101"),(lid,"ZHO-102"),(dock,"ZHO-103"),(pcb,"ZHO-201")]:
            if not ex.execute(ex.createSTEPExportOptions(EXPORT_DIR+"/"+stem+"-R01.step",c)):
                raise RuntimeError("STEP export failed: "+stem)
        if not ex.execute(ex.createFusionArchiveExportOptions(EXPORT_DIR+"/ZHO-100-R01.f3d")):
            raise RuntimeError("Fusion archive export failed")
        if not ex.execute(ex.createSTEPExportOptions(EXPORT_DIR+"/ZHO-100-R01.step")):
            raise RuntimeError("Assembly STEP export failed")
    print("Components",root.occurrences.count,"parameters",params.count,"features",design.timeline.count)
