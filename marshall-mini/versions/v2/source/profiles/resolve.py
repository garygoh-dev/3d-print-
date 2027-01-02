from pathlib import Path
import json

P = Path(__file__).resolve().parent
BBL = P.parent / "squashfs-root" / "resources" / "profiles" / "BBL"


def load(kind, name):
    return json.loads((BBL / kind / (name + ".json")).read_text(encoding="utf-8-sig"))


def resolve(kind, name):
    src = load(kind, name)
    data = resolve(kind, src["inherits"]) if src.get("inherits") else {}
    for inc in src.get("include", []):
        data.update(resolve(kind, inc))
    data.update(src)
    data.pop("include", None)
    data.pop("inherits", None)
    return data


m = resolve("machine", "Bambu Lab P2S 0.4 nozzle")
f = resolve("filament", "Bambu PLA Basic @BBL P2S")
p = resolve("process", "0.16mm Standard @BBL P2S")

if __name__ == "__main__":
    assert m["printer_model"] == "Bambu Lab P2S" and m["nozzle_diameter"] == ["0.4"]
    assert (
        m["name"] in f["compatible_printers"] and m["name"] in p["compatible_printers"]
    )
    assert (
        m["default_nozzle_volume_type"] == ["Standard"]
        and m["single_extruder_multi_material"] == "1"
    )
    assert p["layer_height"] == "0.16"
    assert (
        f["filament_id"] == "GFA00"
        and f["filament_type"] == ["PLA"]
        and f["filament_diameter"] == ["1.75"]
    )
    assert f["textured_plate_temp"] == f["textured_plate_temp_initial_layer"] == ["55"]
    assert (
        f["nozzle_temperature"][0] == f["nozzle_temperature_initial_layer"][0] == "220"
    )
    assert f["filament_max_volumetric_speed"][0] == "21"
    for inc in load("machine", m["name"])["include"]:
        k = inc.split()[-1]
        assert m[k] == load("machine", inc)[k] and "P2S" in m[k]
        print(k, len(m[k]))
    m["printer_settings_id"] = m["name"]
    m["nozzle_volume_type"] = ["Standard"]
    p["print_settings_id"] = p["name"]
    p["wall_loops"] = "3"
    p["enable_support"] = "0"
    # Final first-layer adjustments for the inlaid script and narrow rim.
    p.update(
        wall_generator="arachne",
        elefant_foot_compensation="0.075",
        initial_layer_line_width="0.42",
        initial_layer_speed="30",
        initial_layer_infill_speed="60",
    )
    p["curr_bed_type"] = load("machine", m["printer_model"])["default_bed_type"]
    f["filament_settings_id"] = [f["name"]]
    f["filament_ids"] = [f["filament_id"]]

    def emit(fname, data):
        path = P / (fname + ".json")
        path.write_text(
            json.dumps(data, indent=2) + ("" if fname == "process" else "\n")
        )
        assert (
            json.loads(path.read_text()) == data
            and "inherits" not in data
            and "include" not in data
        )
        print(path, len(data), data["name"])

    emit("machine", m)
    emit("process", p)
    for key, col in [("black", "#000000"), ("white", "#FFFFFF")]:
        emit(key, dict(f, filament_colour=[col]))
