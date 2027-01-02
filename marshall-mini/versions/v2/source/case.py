"""Marshall-style car vent housing. All geometry drawn in mm.
Assembled axes: X right, Y up, +Z toward the person looking at the speaker.
Run build.py in this directory to generate the printable housing.
"""

import json, time
from pathlib import Path
import numpy as np
import shapely as sh
from shapely.geometry import Polygon, box, shape
from shapely.affinity import translate
import manifold3d as md
import trimesh as tm

M, C = md.Manifold, md.CrossSection
out = Path("meshes")
out.mkdir(exist_ok=True)


def rect(w, h, r=0, x=0, y=0, n=6):
    v = box(x - w / 2 + r, y - h / 2 + r, x + w / 2 - r, y + h / 2 - r)
    return v if not r else v.buffer(r, quad_segs=n)


def cs(g):
    loops = []
    for poly in sh.get_parts(sh.orient_polygons(g)):
        if poly.geom_type == "Polygon" and poly.area > 1e-6:
            loops += [
                np.asarray(p.coords[:-1]) for p in (poly.exterior, *poly.interiors)
            ]
    return C(loops)


def slab(g, a, b):
    return M.extrude(cs(g), b - a).translate([0, 0, a])


def cube(w, h, a, b, x=0, y=0, r=0):
    return slab(rect(w, h, r, x, y), a, b)


def fuse(parts):
    return M.batch_boolean(parts, md.OpType.Add)


def cut(part, tools):
    return M.batch_boolean([part] + tools, md.OpType.Subtract)


def repeat(g):
    return [g, g.mirror([1, 0, 0])]


def ends(g):
    return [g, g.mirror([0, 1, 0])]


def yz(poly, x0, x1):
    # points in y,z; profile extruded across x
    return slab(poly, x0, x1).transform([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]])


def xz(poly, y0, y1):
    return slab(poly, -y1, -y0).rotate([90, 0, 0])


def loft(profiles):
    pts = []
    for z, p in profiles:
        pts.extend([(x, y, z) for x, y in p.exterior.coords[:-1]])
    return M.hull_points(np.array(pts, dtype=np.float64))


def to_tm(p):
    p = p.simplify(0.0007)
    assert p.status() == md.Error.NoError
    mm = p.to_mesh()
    obj = tm.Trimesh(
        vertices=mm.vert_properties[:, :3], faces=mm.tri_verts, process=True
    )
    return obj


def save(name, p, single=True):
    obj = to_tm(p)
    ns = len(obj.split(only_watertight=False))
    print(
        name,
        p.status(),
        len(obj.faces),
        obj.is_volume,
        "solids",
        ns,
        "extent",
        np.round(obj.extents, 3),
        "cm3",
        round(obj.volume / 1000, 3),
        flush=True,
    )
    if not obj.is_volume:
        print("broken", tm.repair.broken_faces(obj)[:8], flush=True)
    obj.export(out / (name + ".stl"))
    assert obj.is_volume and (ns == 1 or not single)


def cabinet():
    # The front sits against the bed. The grille is built into the housing.
    body = loft(
        [
            (2.12, rect(89, 39, 4.25)),
            (2.74, rect(90, 40, 4.75)),
            (14.92, rect(90, 40, 4.75)),
            (15.76, rect(88.72, 38.72, 4.11)),
            (16.18, rect(87.72, 37.72, 3.61)),
            (16.32, rect(87, 37, 3.25)),
        ]
    )
    body = body - cube(85.5, 35.5, -1, 14.0, r=2.75)
    # Cabinet feet lie well inside the rounded shoulders.
    foot = yz(
        Polygon(
            [
                (-19.55, 3.7),
                (-20.0, 3.7),
                (-21.37, 4.4),
                (-21.6, 4.75),
                (-21.6, 10.02),
                (-19.55, 12.4),
            ]
        ),
        33.50,
        39.16,
    )
    # The inset and knobs are formed with ramps on the bed side.
    panel = xz(rect(59.0, 9.8, 4.72, 0, 9.20), 19.50, 21.00)
    body = cut(fuse([body, *repeat(foot)]), [panel])
    # Sculpted dials. 45-degree ramps keep the controls supported when printing face down.
    # The indicator is a recess instead of a detached mark.
    caps = []
    for x, r in [(-10.8, 2.97), (0.0, 2.97), (10.8, 2.97), (23.35, 1.35)]:
        ytop = 21.56 if r > 2 else 21.06
        c = (
            M.cylinder(ytop - 19.28, r, r - 0.12, 64)
            .rotate([-90, 0, 0])
            .translate([x, 19.28, 9.20])
        )
        wedge = yz(
            Polygon(
                [
                    (18.8, 4),
                    (23, 4),
                    (23, 9.20 + r - 3.5),
                    (19.5, 9.2 + r),
                    (18.8, 9.2 + r),
                ]
            ),
            x - 4,
            x + 4,
        )
        c = c ^ wedge
        if r > 2:
            notch = xz(rect(0.61, 1.72, 0.29, x, 7.47), ytop - 0.42, ytop + 0.2)
            c = c - notch
        c = c ^ cube(76, 4, 1, 14, 0, 21.50)
        caps.append(c)
    # Indicator dimples next to the dials
    holes = []
    for x in [-23.7, -19.3, 18.65]:
        holes.append(
            M.cylinder(0.85, 0.77 if x == -23.7 else 0.52, quality=24)
            .rotate([-90, 0, 0])
            .translate([x, 19.17, 9.2])
        )
    body = cut(body, holes)
    return body, fuse(caps)
