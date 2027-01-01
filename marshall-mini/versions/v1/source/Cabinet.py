"""Marshall-style car vent housing. All geometry drawn in mm.
Assembled axes: X right, Y up, +Z toward the person looking at the speaker.
Run this file from the source folder, alongside badge.json.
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
# Plate and grille seat heights
face_back, face_front, back0, back1 = 12.8, 14.72, 0.48, 2.88
shelf = 5.76
reach = 12.64
body_depth = 16.32
clip_width = 10.4
clip_half = clip_width / 2
gaps = [1.4, 2.2, 3.0]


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
    if name.startswith("Clip"):
        for x in (-clip_half, clip_half):
            obj.vertices[abs(obj.vertices[:, 0] - x) < 0.002, 0] = x
    obj.export(out / (name + ".stl"))
    assert obj.is_volume and (ns == 1 or not single)


def cabinet():
    # The front lands on the bed. Eased edges and an internal step trap the front grille.
    body = loft(
        [
            (0, rect(89, 39, 4.25)),
            (0.62, rect(90, 40, 4.75)),
            (14.92, rect(90, 40, 4.75)),
            (15.76, rect(88.72, 38.72, 4.11)),
            (16.18, rect(87.72, 37.72, 3.61)),
            (16.32, rect(87, 37, 3.25)),
        ]
    )
    bore = cube(85.50, 35.5, -1, 14.72, r=2.75)
    # constant aperture, bevel only at the front
    aperture = cube(81.6, 32.2, 13.4, 16.0, r=1.65) + loft(
        [(15.82, rect(81.6, 32.2, 1.65)), (16.42, rect(82.8, 33.4, 2.25))]
    )
    button = xz(rect(6, 4.04, 0.48, 44.2, 3.58), 3.09, 10.51)
    body = cut(body, [aperture, bore] + repeat(button))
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
    panel = xz(rect(59.0, 9.8, 4.72, 0, 8.10), 19.50, 21.00)
    body = cut(fuse([body, *repeat(foot)]), [panel])
    # Sculpted dials. 45-degree ramps keep the controls supported when printing face down.
    # The indicator is a recess instead of a detached mark.
    caps = []
    for x, r in [(-10.8, 2.97), (0.0, 2.97), (10.8, 2.97), (23.35, 1.35)]:
        ytop = 21.56 if r > 2 else 21.06
        c = (
            M.cylinder(ytop - 19.28, r, r - 0.12, 64)
            .rotate([-90, 0, 0])
            .translate([x, 19.28, 8.10])
        )
        wedge = yz(
            Polygon(
                [
                    (18.8, 4),
                    (23, 4),
                    (23, 8.10 + r - 3.5),
                    (19.5, 8.1 + r),
                    (18.8, 8.1 + r),
                ]
            ),
            x - 4,
            x + 4,
        )
        c = c ^ wedge
        if r > 2:
            notch = xz(rect(0.61, 1.72, 0.29, x, 6.37), ytop - 0.42, ytop + 0.2)
            c = c - notch
        c = c ^ cube(76, 4, 1, 14, 0, 21.50)
        caps.append(c)
    # Indicator dimples next to the dials
    holes = []
    for x in [-23.7, -19.3, 18.65]:
        holes.append(
            M.cylinder(0.85, 0.77 if x == -23.7 else 0.52, quality=24)
            .rotate([-90, 0, 0])
            .translate([x, 19.17, 8.1])
        )
    body = cut(body, holes)
    return body, fuse(caps)


def grille():
    profile = rect(84.92, 34.92, 2.61)
    word = translate(shape(json.loads(Path("badge.json").read_text())), 0, 0.47)
    stripe = rect(79.15, 1.10, 0.54, 0, -14.94)
    # A narrow dark outline under the raised badge supports every script stroke.
    keepout = word.buffer(0.33, quad_segs=4)
    # Staggered, rounded speaker perforations. Holes above the blister end in a dark floor.
    openings = []
    wells = []
    for row in range(13):
        y = (row - 6) * 2.3 + 0.67
        for col in range(-13, 14):
            x = (col + 0.5 * (row % 2)) * 3.12
            if abs(x) > 39.07:
                continue
            o = rect(2.16, 1.36, 0.54, x, y, n=3)
            if keepout.intersects(o):
                continue
            (wells if abs(y) < 10.8 and abs(x) < 37 else openings).append(o)
    print("open grille holes", len(openings), "blind wells", len(wells), flush=True)
    void = sh.union_all(openings)
    screen = slab(profile - void, face_back, face_front)
    screen = screen - slab(sh.union_all(wells), 13.60, 15)
    return screen, fuse(
        [slab(word, face_front, 15.52), slab(stripe, face_front, 15.36)]
    )


def rear():
    # Rear perimeter, twin spring fingers and pull-through window. Nothing glued.
    base = rect(84.88, 34.88, 2.65)
    finger_slot = sh.union_all(
        [rect(2.72, 26.1, 1.05, u * 39.40, -1.0) for u in [-1, 1]]
        + [rect(6.0, 2.4, 0.5, u * 41.10, 11.42) for u in [-1, 1]]
    )
    cutouts = [finger_slot, rect(10.92, 9.26, 0.33), rect(4.30, 15.45, 1.34, -33.76, 0)]
    # Air passes through the upper and lower grille rows and across the refill membrane.
    for s in (-1, 1):
        for n in range(-6, 7):
            cutouts.append(rect(3.72, 4.30, 1.26, 5.42 * n, s * 13.66))
        for n in range(5):
            for row in (-1, 1):
                cutouts.append(
                    rect(3.38, 5.78, 1.15, s * (9.36 + 4.73 * n), row * 3.68)
                )
    base = slab(base - sh.union_all(cutouts), back0, back1)
    # Latching shoulder: a short ramp on each side of the spring. Two windows in the bezel.
    catch = xz(
        Polygon(
            [
                (41.16, 1.24),
                (42.44, 1.24),
                (42.77, 1.77),
                (43.20, 1.85),
                (44.23, 2.88),
                (44.23, 3.25),
                (42.26, 5.18),
                (41.16, 5.15),
            ]
        ),
        3.60,
        10.00,
    )
    # Backplate carries the refill on its sealed perimeter, clear of the membrane.
    pads = []
    for s in [-1, 1]:
        for x in [-24.4, -11.65, 11.65, 24.4]:
            pads.append(cube(9.2, 3.36, 2.57, shelf, x, s * 8.96, 0.40))
            pads.append(cube(9.2, 1.35, 2.57, reach, x, s * 10.095, 0.38))
        for x in [-36.85, 36.85]:
            pads.append(cube(1.55, 6.8, 2.57, reach, x, s * 6.47, 0.35))
        # limit sideways motion near the centre of the cartridge
        for x in [-32.7, 32.7]:
            pads.append(cube(5.7, 1.35, 2.57, reach, x, s * 10.095, 0.35))
    return fuse([base, *repeat(catch), *pads])


def clip(gap):
    # Side view of a spring clip for a horizontal vent blade.
    # The flange on the inside cannot pull through the slot. Two internal posts
    # limit forward travel so the root cannot touch the membrane.
    a = gap / 2
    # Draw in XY, X is insertion depth away from rear face, Y is height.
    arm = [
        (-0.50, 1.8),
        (1.95, 1.8),
        (4.4, 2.10),
        (7.5, 2.04),
        (19.45, a + 0.4),
        (21.40, a),
        (22.45, a),
        (25.20, a + 0.91),
        (25.38, a + 1.36),
        (25.18, a + 1.74),
        (22.40, a + 2.06),
        (20.20, a + 2.22),
        (7.7, 4.17),
        (3.15, 4.33),
        (-0.5, 4.33),
    ]
    # fixed-width neck and radiused end to the split
    from shapely.affinity import scale

    top = Polygon(arm)
    cross = sh.union_all(
        [
            top,
            scale(top, 1, -1, origin=(0, 0)),
            box(-2.88, -4.33, 3.55, 4.33),
            box(-4.80, -11.27, -2.88, 11.27),
            box(-12.48, 9.76, -4.75, 11.27),
            box(-12.48, -11.27, -4.75, -9.76),
        ]
    )
    cross = cross - sh.Point(3.45, 0).buffer(1.953, quad_segs=12)
    cross = cross.buffer(0.21, quad_segs=4).buffer(-0.21, quad_segs=4)
    cross = cross.buffer(-0.35, quad_segs=5).buffer(0.35, quad_segs=5)
    # Keep fit faces exact after easing corners.
    q = slab(cross, -clip_half, clip_half).rotate([0, 90, 0])
    # One to three recessed dots identify the free gap without a separate label.
    count = gaps.index(gap) + 1
    marks = [
        M.cylinder(0.85, 0.64, quality=24)
        .rotate([0, 90, 0])
        .translate([clip_half - 0.48, 2.40 * (n - (count - 1) / 2), 1.38])
        for n in range(count)
    ]
    return cut(q, marks)


def generate():
    case, dials = cabinet()
    panel, logo = grille()
    cover = rear()
    clips = [clip(g) for g in gaps]
    objs = {
        "Shell": case,
        "Dials": dials,
        "Grille": panel,
        "Script": logo,
        "Back": cover,
        **{f"Clip{i + 1}": c for i, c in enumerate(clips)},
    }
    for k, v in objs.items():
        save(k, v, k not in ["Dials", "Script"])
    for n, p in [("Cabinet", case + dials), ("Front", panel + logo)]:
        save(n, p)
    assy = {
        "Cabinet": case + dials,
        "Front": panel + logo,
        "Back": cover,
        "Clip": clips[1],
    }
    for i, (n, v) in enumerate(assy.items()):
        for a, b in list(assy.items())[:i]:
            volume = (v ^ b).volume()
            print("intersection", n, a, volume, flush=True)
    return objs


if __name__ == "__main__":
    generate()
