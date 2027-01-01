"""Check assembled geometry, clearances and overlap, dimensions in mm."""

import manifold3d as md
import numpy as np
import trimesh as tm
from Cabinet import cube
from pathlib import Path
import re
from zipfile import ZipFile
from xml.etree import ElementTree as et

M, C = md.Manifold, md.CrossSection


def contents(plate, entry):
    data = plate.read(entry)
    if entry == "3D/3dmodel.model":
        # lib3mf assigns fresh production UUIDs to each write.
        data = re.sub(rb' p:UUID="[0-9a-fA-F-]{36}"', b"", data)
    return data


def solid(n):
    t = tm.load("meshes/" + n + ".stl")
    assert t.is_volume and len(t.split(only_watertight=False)) == 1
    s = M(
        md.Mesh(
            np.ascontiguousarray(t.vertices, dtype="f4"),
            np.ascontiguousarray(t.faces, dtype="u4"),
        )
    )
    assert s.status() == md.Error.NoError
    return s


if __name__ == "__main__":
    basic = [solid(n) for n in ["Cabinet", "Back", "Front"]]
    # Estimated cartridge includes intact flat membrane and rounded reservoir.
    refill = cube(70, 17.8, 5.76, 6.18, r=1.7) + cube(61.8, 12.2, 6.16, 11.78, r=2.25)
    for i in range(1, 4):
        clip = solid("Clip" + str(i))
        allparts = [*basic, clip, refill]
        for j, v in enumerate(allparts):
            for k, p in enumerate(allparts[:j]):
                overlap = (v ^ p).volume()
                assert overlap < 0.001, (i, j, k, overlap)
        for step in np.arange(0.0, 29.0, 0.68):
            assert (clip.translate((0, 0, step)) ^ basic[1]).volume() < 0.001
        for step in np.arange(0.0, 17.1, 0.76):
            assert (basic[2].translate((0, 0, -step)) ^ basic[0]).volume() < 0.001
        print("clip", i, "assembled and insertion checks OK")
    view = (
        basic[0].project()
        + basic[1].project()
        + basic[2].project()
        + clip.project()
        + refill.project()
    )
    a = C.square((80.0, 31.8), center=True) - view
    print("line of sight open area across installed part", a.area())
    # Only the accent material differs between the two full plates.
    jade = Path("Print/Marshall-Jade-White.3mf")
    brass = Path("Print/Marshall-MINI.3mf")
    with ZipFile(jade) as white, ZipFile(brass) as gold:
        assert set(white.namelist()) == set(gold.namelist())
        for entry in white.namelist():
            data = contents(gold, entry)
            if entry == "3D/3dmodel.model":
                old = b'<base name="Brass" displaycolor="#E1A84FFF"/>'
                new = b'<base name="Jade White" displaycolor="#FFFFFFFF"/>'
                assert data.count(old) == 1
                data = data.replace(old, new)
            assert contents(white, entry) == data, entry
    for path in Path("Print").glob("*.3mf"):
        with ZipFile(path) as f:
            assert not f.testzip()
            xml = et.fromstring(f.read("3D/3dmodel.model"))
            build = xml.findall(".//{*}build/{*}item")
            assert len(build) == {
                "MINI-Clip-Test": 3,
                "MINI-Fit": 4,
                "Marshall-Face": 2,
            }.get(path.stem, 6)
            print(path.name, "read", len(build), "build items")
