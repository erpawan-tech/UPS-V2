# -*- coding: utf-8 -*-
"""Screenshot generation (FreeCAD GUI only). Called by Generate_Cover.FCMacro."""
import os

import FreeCAD as App
import FreeCADGui as Gui

V = App.Vector
DARK, GREEN = (0.22, 0.23, 0.26), (0.10, 0.50, 0.22)
BRASS = (0.80, 0.65, 0.25)


def colour(name):
    return BRASS if name.startswith("Pillar") else DARK


def render(doc, folder, filename, items, direction, pcb=()):
    """Draw items as temporary objects; pcb objects stay and are shown or hidden."""
    keep = {o.Name for o in doc.Objects if not o.Name.startswith("tmp")}
    for name in [o.Name for o in doc.Objects if o.Name.startswith("tmp")]:
        doc.removeObject(name)
    shown = {o.Name for o in pcb}
    for name in keep:
        obj = doc.getObject(name)
        if not any(i.Name in keep for i in obj.InList):
            obj.ViewObject.Visibility = name in shown
    for i, (shape, col) in enumerate(items):
        obj = doc.addObject("Part::Feature", "tmp%d" % i)
        obj.Shape = shape
        obj.ViewObject.ShapeColor = col
        obj.ViewObject.LineColor = (0.55, 0.55, 0.55)
        obj.ViewObject.DisplayMode = "Flat Lines"
        obj.ViewObject.Selectable = False
    doc.recompute()
    view = Gui.getDocument(doc.Name).activeView()
    view.setAnimationEnabled(False)
    view.setCameraType("Orthographic")
    z = -V(*direction)
    z.normalize()
    up = V(0, 0, 1) if abs(z.z) < 0.99 else V(0, 1, 0)
    x = up.cross(z)
    x.normalize()
    view.setCameraOrientation(App.Rotation(x, z.cross(x), z, "ZXY"))
    view.fitAll()
    Gui.updateGui()
    view.saveImage(os.path.join(folder, filename + ".png"), 1600, 1200, "White")


def moved(shape, dz):
    s = shape.copy()
    s.translate(V(0, 0, dz))
    return s


def render_all(parts, model, board, p, step, folder):
    os.makedirs(folder, exist_ok=True)
    doc = App.newDocument("view_tmp")
    pcb = model["insert"](doc, step) if os.path.exists(step) else []
    extra = [(s, col) for _, s, col in model["stand_ins"](board, p)]
    below = [(s, col) for s, col in extra if s.BoundBox.ZMin < 0]
    cover = [(s, colour(n)) for n, s in parts.items()]
    iso = (-1, 1, -0.8)

    def shot(name, items, direction, with_pcb=True):
        render(doc, folder, name, items, direction, pcb if with_pcb else ())

    shot("01_assembled", cover + extra, iso)
    lift = {"Bottom_Plate": -40, "Spacer_Frame": -20, "Top_Plate": 40}
    shot("02_exploded", [(moved(s, lift.get(n, 18)), colour(n))
                         for n, s in parts.items()] + extra, iso)
    shot("03_side", cover + extra, (0, 1, 0))
    shot("04_frame_over_components", [(parts["Spacer_Frame"], DARK)] + below, (0, 0, 1))
    shot("05_bottom_plate", [(parts["Bottom_Plate"], DARK)], (0, 0, 1), False)
    shot("06_top_plate", [(parts["Top_Plate"], DARK)], (0, 0, -1), False)
    shot("07_pcb_battery_side", extra, (-0.5, 0.7, -1))
    shot("08_pcb_component_side", extra, (-0.3, 0.4, 1))
    App.closeDocument(doc.Name)


def setup_view(doc, colours):
    App.setActiveDocument(doc.Name)
    for obj in doc.Objects:
        if obj.Name in colours:
            obj.ViewObject.ShapeColor = colours[obj.Name]
        elif obj.Name.startswith(("Bottom_", "Spacer_", "Top_", "Pillar")):
            obj.ViewObject.ShapeColor = colour(obj.Name)
    view = Gui.getDocument(doc.Name).activeView()
    view.viewAxonometric()
    view.fitAll()
