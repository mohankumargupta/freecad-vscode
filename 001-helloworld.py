import FreeCAD as App
import Part
import Sketcher

# Parameters
length, width, thickness = 80.0, 60.0, 10.0  # mm

# Create document and body
doc = App.newDocument("001-helloworld")
body = doc.addObject("PartDesign::Body", "Body")

# Sketch on XY plane
sketch = body.newObject("Sketcher::SketchObject", "Sketch")
sketch.AttachmentSupport = (body.getObject("Origin"), ["XZ_Plane"])
sketch.MapMode = "FlatFace"

# Rectangle
p0 = App.Vector(0, 0, 0)
p1 = App.Vector(length, 0, 0)
p2 = App.Vector(length, width, 0)
p3 = App.Vector(0, width, 0)

# Add 4 lines
sketch.addGeometry(Part.LineSegment(p0, p1), False)  # idx 0
sketch.addGeometry(Part.LineSegment(p1, p2), False)  # idx 1
sketch.addGeometry(Part.LineSegment(p2, p3), False)  # idx 2
sketch.addGeometry(Part.LineSegment(p3, p0), False)  # idx 3

# Coincident corners
sketch.addConstraint(Sketcher.Constraint("Coincident", 0, 2, 1, 1))
sketch.addConstraint(Sketcher.Constraint("Coincident", 1, 2, 2, 1))
sketch.addConstraint(Sketcher.Constraint("Coincident", 2, 2, 3, 1))
sketch.addConstraint(Sketcher.Constraint("Coincident", 3, 2, 0, 1))

# Horizontal/Vertical
sketch.addConstraint(Sketcher.Constraint("Horizontal", 0))
sketch.addConstraint(Sketcher.Constraint("Vertical", 1))
sketch.addConstraint(Sketcher.Constraint("Horizontal", 2))
sketch.addConstraint(Sketcher.Constraint("Vertical", 3))

sketch.addConstraint(Sketcher.Constraint('Distance',1,1,3,2, length))
sketch.addConstraint(Sketcher.Constraint('Distance',3,1,3,2, width))
sketch.addConstraint(Sketcher.Constraint('Coincident', 0, 1, -1, 1))

doc.recompute()

# Pad (Part Design)
pad = body.newObject("PartDesign::Pad", "Pad")
pad.Profile = sketch
pad.Length = thickness
pad.Reversed = False
pad.Midplane = False

doc.recompute()
doc.saveAs("001-helloworld.FCStd")
