from case import *
from shapely.affinity import scale
import sys

WIRE = Path(__file__).resolve().parents[2] / "wire"
sys.path.insert(0, str(WIRE / "Source"))
import Wire


def read(s):
    a = tm.load(s)
    assert a.is_volume
    obj = M(
        md.Mesh(
            np.ascontiguousarray(a.vertices, dtype="f4"),
            np.ascontiguousarray(a.faces, dtype="u4"),
        )
    )
    assert obj.status() == md.Error.NoError
    return obj


def cad(part, path):
    part.exportStl(path, tolerance=0.009, angularTolerance=0.12, relative=False)
    return read(path)


def turn(b):
    return b.rotate([0, 180, 0]).translate([0, 0, 16.32])


def design():
    case, caps = cabinet()
    case, caps = map(turn, (case, caps))
    # Recess separating the grille and surround. Keep the front against the plate.
    ring = slab(rect(83.3, 33.95, 2.55) - rect(81.4, 32.05, 1.60), -0.2, 0.84)
    word = scale(
        translate(shape(json.loads(Path("badge.json").read_text())), 0, 0.47),
        -1,
        1,
        origin=(0, 0),
    )
    stripe = rect(79.15, 1.1, 0.54, 0, -14.94)
    logo = slab(word.union(stripe), 0, 0.84)
    voids = []
    wells = []
    keep = word.buffer(0.47)
    for row in range(13):
        y = (row - 6) * 2.30 + 0.67
        for col in range(-13, 14):
            x = -(col + 0.5 * (row % 2)) * 3.12
            if abs(x) > 39.07:
                continue
            r = rect(2.16, 1.36, 0.54, x, y, n=3)
            if keep.intersects(r):
                continue
            # keep the floor solid under the tray, springs and end stops
            clear = abs(y) > 10.4
            if abs(x) > 26.4 and abs(y) < 12.20:
                clear = False
            if any(abs(x - u) < 3.93 for u in [-16.15, 15.10]) and abs(y) < 14.9:
                clear = False
            (voids if clear else wells).append(r)
    print("fully open", len(voids), "blind", len(wells))
    case = cut(
        case,
        [
            ring,
            logo,
            slab(sh.union_all(voids), -0.1, 2.5),
            slab(sh.union_all(wells), -0.1, 1.00),
        ],
    )
    # Original refill cavity opens toward the rear. The factory end features are asymmetric.
    tray = cube(67.1, 18.8, 2.2, 10.88, 1.9, 0, 1.10)
    tray = tray - cube(64.21, 14.90, 4.8, 11.5, 1.945, 0, 1.55)
    tray = cut(
        tray,
        [
            cube(6.2, 4.2, 2.22, 12, x, s * 10.75, 0.6)
            for s in (-1, 1)
            for x in Wire.arm_centres
        ],
    )
    stops = cad(Wire.fuse(Wire.ends()), "ends.stl") ^ cube(89, 23.28, 2.19, 14.5)
    blank = fuse([case, tray, stops])
    save("Inlay", logo, False)
    save("Controls", caps, False)
    accent = logo + caps
    save("Jade", accent, False)
    for i in [1, 2]:
        Wire.D = 15.04 + (i - 1) * 0.64
        Wire.hook_z = 13.56 + (i - 1) * 0.64
        arm = cad(Wire.flexure(0), "spring.stl")
        allarms = [a.translate([x, 0, 0]) for a in ends(arm) for x in Wire.arm_centres]
        part = fuse([blank] + allarms)
        save("Charcoal" + str(i), part)
        save("Combined" + str(i), part + accent)
        assert abs((part ^ accent).volume()) < 0.001
        # Matching catch/seat geometry in a small gauge
        gauge = read(WIRE / "CAD" / f"Gauge-0{i}.stl")
        save("Gauge" + str(i), gauge)
        print("gauge", i, gauge.bounding_box())
        for x, y, z, l, w, h in [
            (0, 0, 11.24, 76, 18, 1.95),
            (32.5, 0, 11.22, 6.4, 21.4, 1.95),
            (-37.20, 0, 4.38, 5.40, 14.5, 6.5),
            (39, 0, 11.13, 3.1, 9, 1.9),
            (2, 0, 5.28, 61.8, 12.2, 5.6),
            (1.3, 0, 10.881, 70.0, 17.8, 0.33),
        ]:
            r = cube(l, w, z, z + h, x, y)
            print("fit", x, w, round((r ^ part).volume(), 4))
        print(
            "air",
            (C.square((81, 31.6), center=True) - (part + accent).project()).area(),
        )
        b = part + accent
        prev = None
        for z in np.arange(0.10, Wire.D, 0.16):
            now = b.slice(z)
            if prev is not None:
                for piece in now.decompose():
                    if piece.area() > 0.004 and (prev ^ piece).area() < 0.001:
                        print("FLOAT", z, piece.bounds())
            prev = now


if __name__ == "__main__":
    design()
