from pathlib import Path
import manifold3d as m, numpy as np

for name in ["Cabinet", "Front", "Back", "Clip1", "Clip2", "Clip3"]:
    s = np.memmap(
        "meshes/" + name + ".stl",
        mode="r",
        dtype=[("n", "<f4", (3,)), ("verts", "<f4", (3, 3)), ("a", "<u2")],
        offset=84,
    )
    v, t = np.unique(s["verts"].reshape(-1, 3), axis=0, return_inverse=True)
    b = m.Manifold(m.Mesh(v.copy(), t.reshape(-1, 3).astype("uint32")))
    if name == "Cabinet":
        b = b.rotate([180, 0, 0])
    if name.startswith("Clip"):
        b = b.rotate([0, -90, 0])
    b = b.translate([0, 0, -b.bounding_box()[2]])
    print(name, b.status(), b.volume(), b.bounding_box(), flush=True)
    prev = None
    for z in np.arange(0.079, b.bounding_box()[5], 0.16):
        regions = b.slice(z)
        parts = regions.decompose()
        if prev is not None:
            for piece in parts:
                if piece.area() > 0.005 and (prev ^ piece).area() < 0.001:
                    print("FLOAT", z, piece.bounds())
            over = regions - prev.offset(0.26)
            if over.area() > 0.3:
                print(
                    "overhang",
                    round(z, 2),
                    round(over.area(), 2),
                    [tuple(round(t, 2) for t in p.bounds()) for p in over.decompose()][
                        :5
                    ],
                )
        if prev is None or old != len(parts):
            print("regions", round(z, 2), len(parts))
        old = len(parts)
        prev = regions
