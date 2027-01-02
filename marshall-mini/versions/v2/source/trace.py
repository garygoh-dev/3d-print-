import re, fitz
from pathlib import Path


def trace(path, name):
    lines = Path(path).read_text().split("; CHANGE_LAYER")[1].splitlines()
    if not "Gauge" in name:
        src = "#EEEEEE"
        fill = "#151515"
        mode = 1
    else:
        src = fill = "#151515"
        mode = 0
    paths = [[], []]
    x = y = 0
    width = 0.5
    for line in lines:
        if line.startswith("; LINE_WIDTH:"):
            width = float(line.split(":")[1])
        if line.startswith("T0"):
            mode = 0
        if line.startswith("T1"):
            mode = 1
        if not line.startswith(("G1 ", "G0 ", "G2 ", "G3 ")):
            continue
        p = {
            a: float(b) for a, b in re.findall("([XYE])(-?[0-9.]+)", line.split(";")[0])
        }
        px, py = x, y
        x, y = p.get("X", x), p.get("Y", y)
        if (
            81 < x < 175
            and 105 < y < 151
            and p.get("E", 0) > 0
            and 0 < abs(x - px) + abs(y - py) < 92
        ):
            paths[mode].append(
                f'<path d="M{256 - px} {256 - py} L{256 - x} {256 - y}" stroke-width="{width}"/>'
            )
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="81 105 94 46"><rect x="81" y="105" width="94" height="46" fill="#a89a84"/>'
    for group, col in zip(paths, (fill, src)):
        svg += f'<g stroke="{col}" stroke-linecap="round">' + "".join(group) + "</g>"
    svg += "</svg>"
    with fitz.open(stream=svg.encode(), filetype="svg") as doc:
        doc[0].get_pixmap(matrix=fitz.Matrix(12, 12)).save(name + ".png")
    print(name, list(map(len, paths)))


if __name__ == "__main__":
    trace("final/plate_2.gcode", "First-layer")
    trace("final/plate_1.gcode", "Gauge-layer")
