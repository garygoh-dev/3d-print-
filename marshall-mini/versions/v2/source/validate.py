from pathlib import Path
import hashlib, json, math, sys, re
from zipfile import ZipFile, ZIP_DEFLATED
import xml.etree.ElementTree as et

d = Path("final")
src = d / "Marshall-Rituals-P2S.3mf"
out = Path("Marshall-Rituals-P2S.3mf")
report = json.loads((d / "result.json").read_text())
assert report["return_code"] == 0 and len(report["sliced_plates"]) == 3
with ZipFile(src) as f:
    files = {p: f.read(p) for p in f.namelist()}
machine = json.loads(
    Path("squashfs-root/resources/profiles/BBL/machine/Bambu Lab P2S.json").read_text()
)
data = json.loads(files["Metadata/project_settings.config"])
for k in (
    "printer_model",
    "printer_settings_id",
    "layer_height",
    "curr_bed_type",
    "wall_loops",
    "enable_support",
    "filament_settings_id",
    "filament_colour",
    "nozzle_diameter",
    "filament_type",
    "filament_ids",
    "nozzle_volume_type",
):
    print(k, data.get(k))
assert data["printer_model"] == machine["name"] == "Bambu Lab P2S"
assert data["filament_colour"] == ["#000000", "#FFFFFF"] and data[
    "nozzle_diameter"
] == ["0.4"]
assert (
    data["layer_height"] == "0.16"
    and data["wall_loops"] == "3"
    and data["enable_support"] == "0"
)
assert data["curr_bed_type"] == "Textured PEI Plate"
plateinfo = et.fromstring(files["Metadata/slice_info.config"]).findall("plate")
assert len(plateinfo) == 3
for idx, preview in enumerate(("fit", "1", "2"), 1):
    base = "Metadata/plate_" + str(idx)
    code = files[base + ".gcode"]
    assert code == (d / f"plate_{idx}.gcode").read_bytes()
    assert (
        hashlib.md5(code).hexdigest().upper()
        == files[base + ".gcode.md5"].decode().strip().upper()
    )
    assert b"; printer_settings_id = Bambu Lab P2S 0.4 nozzle" in code
    assert b"; curr_bed_type = Textured PEI Plate" in code
    assert b"; nozzle_diameter = 0.4" in code
    assert (
        code.count(b"\nT65535\n") == 1
        and b"; pull back filament to AMS\nM620 S65535\nT65535" in code
    )
    layers = code.count(b"; CHANGE_LAYER")
    assert layers == [98, 94, 98][idx - 1]
    pl = report["sliced_plates"][idx - 1]
    assert not pl["warning_message"]
    assert len(pl["objects"]) == (2 if idx == 1 else 1)
    metadata = {
        n.attrib["key"]: n.attrib["value"]
        for n in plateinfo[idx - 1].findall("metadata")
    }
    assert metadata["printer_model_id"] == machine["model_id"]
    assert metadata["outside"] == "false" and metadata["support_used"] == "false"
    assert [n.get("color") for n in plateinfo[idx - 1].findall("filament")] == [
        "#000000",
        "#FFFFFF",
    ][: min(idx, 2)]
    print(
        idx,
        layers,
        metadata["weight"],
        metadata["prediction"],
        pl["filament_change_times"],
        [o["bbox"] for o in pl["objects"]],
    )
    # On Linux the command-line slicer leaves the preview tower area and height uninitialised.
    # Match its first-layer rectangle and initial layer height. No changes to toolpaths.
    previewinfo = json.loads(files[base + ".json"])
    for o in previewinfo["bbox_objects"]:
        x0, y0, x1, y1 = o["bbox"]
        assert 0 < x0 < x1 < 256 and 0 < y0 < y1 < 256
        if o["name"] == "wipe_tower":
            o["area"] = round((x1 - x0) * (y1 - y0), 5)
            o["layer_height"] = float(re.search(rb"; Z_HEIGHT: ([0-9.]+)", code)[1])
    files[base + ".json"] = json.dumps(
        previewinfo, allow_nan=False, separators=(",", ":")
    ).encode()
    for size, sfx in [(512, ""), (128, "_small")]:
        png = Path(f"thumb{preview}-{size}.png").read_bytes()
        assert png.startswith(b"\x89PNG") and int.from_bytes(png[16:20], "big") == size
        files[base + sfx + ".png"] = png
with ZipFile(out, "w", compression=ZIP_DEFLATED, compresslevel=6) as z:
    for p, v in files.items():
        z.writestr(p, v)
with ZipFile(out) as a, ZipFile(src) as b:
    assert a.testzip() == None
    for p in b.namelist():
        if not p.endswith(".json"):
            assert a.read(p) == b.read(p)
    assert all(
        n.attrib["Target"].lstrip("/") in files
        for n in et.fromstring(a.read("_rels/.rels"))
    )
print(out, out.stat().st_size)
