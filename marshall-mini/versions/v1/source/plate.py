"""Plate layouts for a 256 mm bed. No machine or hot-end instructions."""

from pathlib import Path
from xml.etree import ElementTree as et
from zipfile import ZipFile, ZIP_DEFLATED
import lib3mf as lib
import trimesh as tm
import math, numpy as np

P = Path("Print")
P.mkdir(exist_ok=True)
F = Path("Singles")
F.mkdir(exist_ok=True)
w = lib.get_wrapper()
names = {
    "Shell": "Cabinet shell",
    "Dials": "Dials and toggle",
    "Grille": "Speaker cloth",
    "Script": "Script and pinstripe",
    "Back": "Perforated lid",
    "Clip1": "Clip A - 1.4 mm",
    "Clip2": "Clip B - 2.2 mm",
    "Clip3": "Clip C - 3.0 mm",
}
locations = {
    "Cabinet": (101, 176),
    "Front": (101, 125),
    "Back": (101, 79),
    "Clip1": (182, 95),
    "Clip2": (182, 126),
    "Clip3": (182, 157),
}
splits = {"Cabinet": ["Shell", "Dials"], "Front": ["Grille", "Script"]}


def pose(key, part):
    obj = tm.load("meshes/" + part + ".stl")
    if key == "Cabinet":
        obj.apply_transform(tm.transformations.rotation_matrix(math.pi, [1, 0, 0]))
        obj.apply_translation([0, 0, 16.32])
    elif key == "Front":
        obj.apply_translation([0, 0, -12.8])
    elif key == "Back":
        obj.apply_translation([0, 0, -0.48])
    else:
        obj.apply_transform(tm.transformations.rotation_matrix(-math.pi / 2, [0, 1, 0]))
        obj.apply_translation([-6.5, 0, 5.2])
    obj.vertices[np.abs(obj.vertices) < 0.0009] = 0
    return obj


def node(e, k, v):
    et.SubElement(e, "metadata", key=k, value=str(v))


BRASS = ("Brass", (225, 168, 79))
JADE = ("Jade White", (255, 255, 255))


def write_plate(stem, positions, accent=2, trim=BRASS):
    target = P / (stem + ".3mf")
    model = w.CreateModel()
    materials = model.AddBaseMaterialGroup()
    props = []
    for label, colour in [("Charcoal", (38, 37, 35)), trim]:
        props.append(materials.AddMaterial(label, w.RGBAToColor(*colour, 255)))
    cfg = et.Element("config")
    ns = 0
    boxes = []
    for key, (px, py) in positions.items():
        pieces = (
            splits[key]
            if (key in splits and (accent == 2 or (accent == 1 and key == "Front")))
            else [key]
        )
        vv = []
        for k in pieces:
            t = pose(key, k)
            mesh = model.AddMeshObject()
            mesh.SetName(names.get(k, k))
            mesh.SetGeometry(
                [lib.Position(tuple(p)) for p in t.vertices],
                [lib.Triangle(tuple(map(int, f))) for f in t.faces],
            )
            assert mesh.IsManifoldAndOriented() and mesh.IsValid()
            slot = 2 if k in ["Dials", "Script"] else 1
            mesh.SetObjectLevelProperty(
                materials.GetUniqueResourceID(), props[slot - 1]
            )
            vv.append((mesh, slot))
            ns += 1
        if len(vv) == 1:
            obj = vv[0][0]
        else:
            obj = model.AddComponentsObject()
            obj.SetName(key)
            for m, slot in vv:
                obj.AddComponent(m, w.GetIdentityTransform())
        tr = w.GetIdentityTransform()
        tr.Fields[3][0] = px
        tr.Fields[3][1] = py
        model.AddBuildItem(obj, tr)
        full = pose(key, key)
        full.export(F / (key + ".stl"))
        bounds = full.bounds + np.array([px, py, 0])
        boxes.append(bounds)
        assert (
            np.all(bounds[0] >= -1e-5)
            and abs(bounds[0, 2]) < 0.001
            and np.all(bounds[1] < 256)
        ), (key, bounds)
        eo = et.SubElement(cfg, "object", id=str(obj.GetModelResourceID()))
        node(eo, "name", names.get(key, key))
        node(eo, "extruder", 1)
        for m, slot in vv:
            ep = et.SubElement(
                eo, "part", id=str(m.GetModelResourceID()), subtype="normal_part"
            )
            node(ep, "name", m.GetName())
            node(ep, "extruder", slot)
    for i, (l, h) in enumerate(boxes):
        for j in range(i):
            l2, h2 = boxes[j]
            assert any(np.maximum(l, l2)[:2] - np.minimum(h, h2)[:2] > 4)
    model.QueryWriter("3mf").WriteToFile(str(target))
    et.indent(cfg)
    with ZipFile(target, "r") as f:
        entries = {k: f.read(k) for k in f.namelist()}
    # Match the plate's volume IDs and material slots in the slicer metadata.
    config = et.tostring(cfg, encoding="utf-8", xml_declaration=True)
    modelxml = et.fromstring(entries["3D/3dmodel.model"])
    objdict = {o.get("id"): o for o in modelxml.findall(".//{*}object")}
    for elem in cfg.findall("object"):
        assert elem.get("id") in objdict
        for part in elem.findall("part"):
            assert objdict[part.get("id")].get("name") == part[0].get("value")
    entries["Metadata/model_settings.config"] = config
    entries["[Content_Types].xml"] = entries["[Content_Types].xml"].replace(
        b"</Types>",
        b'<Default Extension="config" ContentType="application/xml"/></Types>',
    )
    with ZipFile(target, "w", ZIP_DEFLATED, compresslevel=6) as f:
        for k, v in entries.items():
            f.writestr(k, v)
    checked = w.CreateModel()
    reader = checked.QueryReader("3mf")
    reader.SetStrictModeActive(True)
    reader.ReadFromFile(str(target))
    assert reader.GetWarningCount() == 0
    it = checked.GetMeshObjects()
    n = 0
    while it.MoveNext():
        mesh = it.GetCurrentMeshObject()
        assert mesh.IsValid() and mesh.IsManifoldAndOriented()
        n += 1
    assert n == ns
    print(
        target, "checked", n, "meshes,", len(boxes), "objects, no overlaps", flush=True
    )


if __name__ == "__main__":
    write_plate("Marshall-Jade-White", locations, trim=JADE)
    write_plate("Marshall-MINI", locations)
    write_plate("Marshall-Low-Waste", locations, 1)
    write_plate("Marshall-Mono", locations, 0)
    write_plate(
        "MINI-Clip-Test",
        {"Clip1": (128, 97), "Clip2": (128, 128), "Clip3": (128, 159)},
        0,
    )
    write_plate(
        "MINI-Fit",
        {
            "Back": (128, 105),
            "Clip1": (80, 147),
            "Clip2": (128, 147),
            "Clip3": (176, 147),
        },
        0,
    )
    write_plate("Marshall-Face", {"Cabinet": (128, 154), "Front": (128, 102)})
