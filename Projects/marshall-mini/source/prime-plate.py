"""Rebuild the unsliced P2S plate with a locally supplied upright funnel STL."""
import argparse
import hashlib
import json
from pathlib import Path
from uuid import uuid4
import xml.etree.ElementTree as ET
import zipfile

import numpy as np
import trimesh

PROJECT = Path(__file__).resolve().parents[1]
BASE = PROJECT / "slicer/marshall-mini-v03-pla-06.3mf"
# The object IDs, transforms and filament vectors below belong to this exact save.
BASE_SHA256 = "b6f4deb0b38b720311783d353794f07773d73109b9cc103fd6a22d831b0321bb"
PROFILE = "Metadata/project_settings.config"
MODEL = "3D/3dmodel.model"
PARTS = "3D/Objects/object_1.model"
SETTINGS = "Metadata/model_settings.config"


def profile(data):
    cfg = json.loads(data)
    # This two-PLA project has one or three values per spool. Machine limits
    # and the travel endpoints are independent of the number of spools.
    for key, values in cfg.items():
        if key.startswith("machine_") or key == "start_end_points":
            continue
        if isinstance(values, list) and len(values) in (2, 6):
            values.extend(values[:len(values) // 2])
    for key in ("different_settings_to_system", "inherits_group"):
        cfg[key].insert(3, cfg[key][1])
    overrides = dict(print_sequence="by layer", independent_support_layer_height="0",
                     enable_prime_tower="1", flush_into_support="0")
    cfg.update(overrides, filament_colour=["#000000", "#FFFFFF", "#F7E948"],
               filament_self_index=list("111222333"),
               flush_volumes_matrix="0 670 640 190 0 260 240 430 0".split(),
               wipe_tower_x=["97"], wipe_tower_y=["125"])
    changed = cfg["different_settings_to_system"]
    changed[0] = ";".join(sorted(set(changed[0].split(";")).union(overrides)))
    return json.dumps(cfg, indent=4).encode()


def insert(xml, tag, content):
    end = f"</{tag}>".encode()
    if xml.count(end) != 1:
        raise ValueError(f"Expected one {tag} element")
    return xml.replace(end, content.encode() + end)


def add_funnel(files, mesh):
    if not mesh.is_volume or not np.allclose(mesh.extents, [58.38, 27.57, 37.40], atol=.15):
        raise ValueError("Expected a closed upright Dry Pods funnel in millimetres")
    if np.ptp(mesh.vertices[mesh.vertices[:, 2] < mesh.bounds[0, 2] + .2, 1]) > 20:
        raise ValueError("Orient the funnel with the narrow foot on the bed")
    mesh.apply_translation([-mesh.bounds[:, 0].mean(), -mesh.bounds[:, 1].mean(),
                            -mesh.bounds[0, 2]])
    verts = "".join('<vertex x="%.8f" y="%.8f" z="%.8f"/>' % tuple(v)
                    for v in mesh.vertices)
    faces = "".join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(f)
                    for f in mesh.faces)
    files[PARTS] = insert(files[PARTS], "resources", f"""
    <object id="8" p:UUID="{uuid4()}" type="model">
      <mesh><vertices>{verts}</vertices><triangles>{faces}</triangles></mesh>
    </object>""")
    model = insert(files[MODEL], "resources", f"""
    <object id="9" p:UUID="{uuid4()}" type="model"><components>
      <component p:path="/{PARTS}" objectid="8" p:UUID="{uuid4()}"
        transform="1 0 0 0 1 0 0 0 1 0 0 0"/>
    </components></object>""")
    model = model.replace(b'0 0 1 0 0 0" printable', b'0 0 1 -33 -63 0" printable')
    files[MODEL] = insert(model, "build", f"""
    <item objectid="9" p:UUID="{uuid4()}" transform="1 0 0 0 1 0 0 0 1 160 191 0"
          printable="1"/>""")
    root = ET.fromstring(files[SETTINGS])
    plate = root.find("plate")
    for entry in plate.findall("metadata"):
        key = entry.get("key")
        if key == "gcode_file":
            plate.remove(entry)
        elif key in ("filament_maps", "filament_volume_maps"):
            entry.set("value", entry.get("value") + " " + entry.get("value").split()[0])
        elif key == "plater_name":
            entry.set("value", "Marshall PLA 06 + Yellow Funnel")
    obj = ET.Element("object", id="9")
    root.insert(list(root).index(plate), obj)
    for key, value in dict(name="Dry Pods Funnel - PLA Basic Yellow", extruder="3",
                           enable_support="0", brim_type="no_brim", wall_loops="2").items():
        ET.SubElement(obj, "metadata", key=key, value=value)
    ET.SubElement(obj, "metadata", face_count=str(len(mesh.faces)))
    part = ET.SubElement(obj, "part", id="8", subtype="normal_part", uuid=str(uuid4()))
    ET.SubElement(part, "metadata", key="name", value="Funnel - AI@GI@88 - MakerWorld 3038428")
    ET.SubElement(part, "metadata", key="matrix", value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1")
    ET.SubElement(part, "metadata", key="extruder", value="3")
    ET.SubElement(part, "mesh_stat", face_count=str(len(mesh.faces)), edges_fixed="0",
                  degenerate_facets="0", facets_removed="0", facets_reversed="0", backwards_edges="0")
    instance = ET.SubElement(plate, "model_instance")
    for key, value in dict(object_id="9", instance_id="0", identify_id="31").items():
        ET.SubElement(instance, "metadata", key=key, value=value)
    files[SETTINGS] = ET.tostring(root, encoding="utf-8", xml_declaration=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("funnel", type=Path, help="Funnel STL exported in mm, mouth up")
    args = parser.parse_args()
    if hashlib.sha256(BASE.read_bytes()).hexdigest() != BASE_SHA256:
        parser.error("Restore the original PLA 06 project before rebuilding")
    with zipfile.ZipFile(BASE) as source:
        files = {key: source.read(key) for key in source.namelist()
                 if not key.startswith(("Metadata/_rels/", "Metadata/slice_info.",
                                        "Metadata/filament_sequence.", "Metadata/plate_1.json",
                                        "Metadata/plate_1.gcode"))}
    files[PROFILE] = profile(files[PROFILE])
    add_funnel(files, trimesh.load_mesh(args.funnel, file_type="stl"))
    output = PROJECT / "generated/marshall-mini-v03-pla-06-prime-tower.3mf"
    output.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(output, "x", zipfile.ZIP_DEFLATED) as target:
        for name, data in files.items():
            target.writestr(name, data)
    print(f"Open as a project and slice in Bambu Studio: {output}")


if __name__ == "__main__":
    main()
