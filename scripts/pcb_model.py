# -*- coding: utf-8 -*-
"""
Actual PCB model, exported from KiCad to reference/UPS_V2_PCB.step.

Five parts have no 3D model in the KiCad libraries on the design PC; they are
drawn here as simple stand-ins of about the right size.
"""
import os

import FreeCAD as App
import Part

V = App.Vector
STEP_T = 1.51                      # board thickness in the exported STEP
# KiCad has +Z on the SMD side; the cover model has the SMD side facing down.
PLACE = App.Placement(V(0, 0, STEP_T), App.Rotation(V(1, 0, 0), 180))

BLACK, PINK = (0.08, 0.08, 0.09), (0.95, 0.68, 0.76)
IVORY, GREY = (0.92, 0.90, 0.80), (0.30, 0.30, 0.32)


def _box(x0, y0, x1, y1, z0, z1):
    return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def stand_ins(board, p):
    """[(name, shape, colour)] for the parts missing from the STEP file."""
    out = []
    for ref, side, name, x0, y0, x1, y1 in board["PARTS"]:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        if name.startswith("L_"):
            h = p["height_inductor"]
            out.append((ref, _box(cx - 6.35, cy - 6.35, cx + 6.35, cy + 6.35, -h, 0), GREY))
        elif "PHD" in name:
            out.append((ref + "_header", _box(x0, y0, x1, y1, -p["height_header"], 0), IVORY))
        elif name.startswith("HTSSOP"):
            out.append((ref, _box(cx - 2.2, cy - 2.5, cx + 2.2, cy + 2.5, -1.2, 0), BLACK))
        elif name.startswith("Fuse"):
            out.append((ref, _box(cx - 2.5, cy - 1.25, cx + 2.5, cy + 1.25, -0.7, 0), IVORY))
        elif name.startswith("BAT"):
            # 77.7 x 59.7 x 21.5 open holder with three 18650 cells
            t = p["pcb_thickness"]
            tray = _box(cx - 38.85, cy - 29.85, cx + 38.85, cy + 29.85, t, t + 21.5)
            tray = tray.cut(_box(cx - 33.0, cy - 28.35, cx + 33.0, cy + 28.35, t + 3, t + 22))
            tray = tray.cut(_box(cx - 33.0, cy - 31, cx + 33.0, cy + 31, t + 11, t + 22))
            out.append((ref + "_holder", tray, BLACK))
            for i, dy in enumerate((-18.9, 0.0, 18.9)):
                cell = Part.makeCylinder(9.3, 65.0, V(cx - 32.5, cy + dy, t + 12.3), V(1, 0, 0))
                out.append(("cell_%d" % (i + 1), cell, PINK))
    return out


def solids(path):
    """[(name, shape)] from the STEP file, moved into cover coordinates."""
    shape = Part.read(path)
    shape.transformShape(PLACE.toMatrix(), True)
    found = []
    for i, s in enumerate(shape.Solids):
        bb = s.BoundBox
        found.append(("PCB" if bb.XLength > 60 else
                      "part at (%.1f, %.1f)" % (bb.Center.x, bb.Center.y), s))
    return found


def insert(doc, path):
    """Import the STEP file into doc with its own colours. Returns new objects."""
    before = {o.Name for o in doc.Objects}
    if App.GuiUp:
        import ImportGui as importer
    else:
        import Import as importer
    importer.insert(path, doc.Name)
    new = [o for o in doc.Objects if o.Name not in before]
    names = {o.Name for o in new}
    for o in new:
        if not any(i.Name in names for i in o.InList) and hasattr(o, "Placement"):
            o.Placement = PLACE.multiply(o.Placement)
    doc.recompute()
    return new
