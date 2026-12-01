"""Create a parameter-driven R02 faceplate in a new Fusion design.

Run through Utilities > Scripts and Add-Ins. Set EXPORT_DIR if an F3D
archive is desired. All plate and hole sizes are in millimetres.
"""
import os
import adsk.core
import adsk.fusion

EXPORT_DIR = ""


def run(context):
    app = adsk.core.Application.get()
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    doc.name = "ZHO-102 Optical faceplate R02"
    design = adsk.fusion.Design.cast(app.activeProduct)
    root = design.rootComponent
    value = adsk.core.ValueInput.createByString
    point = adsk.core.Point3D.create
    direction = adsk.fusion.DimensionOrientations
    ops = adsk.fusion.FeatureOperations
    parameters = {
        "plateWidth": "80 mm", "plateHeight": "56 mm", "plateThickness": "3 mm",
        "screwX": "plateWidth/2-6 mm", "screwY": "plateHeight/2-6 mm",
        "mountDiameter": "2.8 mm", "opticX": "-0.639 mm", "opticY": "7.009 mm",
        "sightDiameter": "20 mm", "redX": "-12 mm", "redY": "16 mm",
        "indicatorDiameter": "3.2 mm"
    }
    for key, expression in parameters.items():
        design.userParameters.add(key, value(expression), "mm", "R02 optical fit study")

    def magnitude(expr):
        return design.unitsManager.evaluateExpression(expr, "mm")

    def constrain_location(sketch, vertex, x, y):
        for expression, orientation in ((x, direction.HorizontalDimensionOrientation),
                                        (y, direction.VerticalDimensionOrientation)):
            pos = vertex.geometry
            dimension = sketch.sketchDimensions.addDistanceDimension(
                sketch.originPoint, vertex, orientation, point(pos.x + .3, pos.y + .4, 0))
            dimension.parameter.expression = expression if magnitude(expression) > 0 else "-(" + expression + ")"

    def extrude(sketch, operation, name):
        features = root.features.extrudeFeatures
        feature_input = features.createInput(sketch.profiles.item(0), operation)
        feature_input.setDistanceExtent(False, value("plateThickness"))
        features.add(feature_input).name = name
        sketch.isVisible = False

    outline = root.sketches.add(root.xYConstructionPlane)
    outline.name = "Centred billet"
    w, h = magnitude("plateWidth"), magnitude("plateHeight")
    rectangle = outline.sketchCurves.sketchLines.addTwoPointRectangle(
        point(-w / 2, -h / 2, 0), point(w / 2, h / 2, 0))
    first = rectangle.item(0).startSketchPoint
    constrain_location(outline, first, "-plateWidth/2", "-plateHeight/2")
    for edge, orientation, expression in (
            (rectangle.item(0), direction.HorizontalDimensionOrientation, "plateWidth"),
            (rectangle.item(1), direction.VerticalDimensionOrientation, "plateHeight")):
        dim = outline.sketchDimensions.addDistanceDimension(
            edge.startSketchPoint, edge.endSketchPoint, orientation, point(w / 2 + .3, -h / 2 - .4, 0))
        dim.parameter.expression = expression
    extrude(outline, ops.NewBodyFeatureOperation, "Plate billet")

    holes = [("Sight opening", "opticX", "opticY", "sightDiameter"),
             ("Capture indicator", "redX", "redY", "indicatorDiameter"),
             ("Power indicator", "-20 mm", "14 mm", "indicatorDiameter"),
             ("Arm button", "-26 mm", "2 mm", "7 mm"),
             ("Disable toggle", "26 mm", "2 mm", "6.5 mm")]
    for x in ("-screwX", "screwX"):
        for y in ("-screwY", "screwY"):
            holes.append(("Lid screw", x, y, "mountDiameter"))
    for name, x, y, diameter in holes:
        sk = root.sketches.add(root.xYConstructionPlane)
        sk.name = name + " position"
        px, py = magnitude(x), magnitude(y)
        circle = sk.sketchCurves.sketchCircles.addByCenterRadius(point(px, py, 0), magnitude(diameter) / 2)
        constrain_location(sk, circle.centerSketchPoint, x, y)
        dim = sk.sketchDimensions.addDiameterDimension(circle, point(px + .5, py + .5, 0))
        dim.parameter.expression = diameter
        extrude(sk, ops.CutFeatureOperation, name)
    if EXPORT_DIR:
        manager = design.exportManager
        manager.execute(manager.createFusionArchiveExportOptions(os.path.join(EXPORT_DIR, "ZHO-102-faceplate-R02.f3d")))
