import json
from pathlib import Path


def item(name, slot=1, x=128, group=1):
    return dict(
        path=f"meshes/{name}.stl",
        count=1,
        filaments=[slot],
        pos_x=[x],
        pos_y=[128],
        pos_z=[0],
        assemble_index=[group],
    )


def write(name, items):
    Path(name + ".json").write_text(
        json.dumps(
            {
                "plates": [
                    dict(
                        plate_name="Marshall " + name, need_arrange=False, objects=items
                    )
                ]
            },
            indent=2,
        )
    )


for i in (1, 2):
    write("Front" + str(i), [item("Charcoal" + str(i)), item("Jade", 2)])
write("Fit", [item("Gauge1", 1, 117, 0), item("Gauge2", 1, 139, 0)])
order = ["Fit", "Front1", "Front2"]
ps = []
for k, name in zip(
    order,
    ["Fit check - both catches", "One hole - snug", "Two holes - extra clearance"],
):
    plate = json.loads(Path(k + ".json").read_text())["plates"][0]
    plate["plate_name"] = name
    ps.append(plate)
Path("Marshall-Rituals-P2S.json").write_text(json.dumps({"plates": ps}, indent=2))
