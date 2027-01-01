"""Inspect the plate geometry at the layer heights in the archived P2S profile."""

import argparse
import json
from pathlib import Path
from zipfile import ZipFile

import manifold3d as md
import numpy as np
import trimesh as tm
from shapely import Polygon, unary_union

import cover

PROJECT = Path(__file__).resolve().parent / "Xiaomi-A1-Remote-Cover-P2S-v1.3mf"


def compare_v1(body):
    """Compare all triangle coordinates after the same rotation and centring as V1."""
    reference = tm.load_scene(PROJECT).to_mesh()
    if not reference.is_volume or reference.body_count != 1:
        raise ValueError("V1 should contain exactly one solid")
    model_triangles = (body.triangles - body.bounds.mean(axis=0)) * [-1, -1, 1]
    reference_triangles = reference.triangles - reference.bounds.mean(axis=0)
    np.testing.assert_allclose(model_triangles, reference_triangles, atol=1e-5, rtol=0)
    print(f"All {len(body.faces)} triangles match V1 within 0.00001 mm.")


def check_layers(body):
    # This is a geometric check. The slicer still controls the extrusion paths.
    with ZipFile(PROJECT) as package:
        profile = json.loads(package.read("Metadata/project_settings.config"))
    first = float(profile["initial_layer_print_height"])
    step = float(profile["layer_height"])
    solid = md.Manifold(
        md.Mesh64(
            np.ascontiguousarray(body.vertices, dtype=np.float64),
            np.ascontiguousarray(body.faces, dtype=np.uint64),
        )
    )
    if solid.status() != md.Error.NoError or solid.genus() != 0:
        raise ValueError("Invalid mesh")
    midplanes = np.r_[first / 2, np.arange(first + step / 2, body.bounds[1, 2], step)]
    previous = None
    steep = []
    for layer, z in enumerate(midplanes, start=1):
        parts = [Polygon(path).simplify(0.003) for path in solid.slice(z).to_polygons()]
        if not parts or not all(p.is_valid for p in parts):
            raise ValueError(f"Invalid slice at layer {layer}")
        current = unary_union(parts)
        if previous is not None:
            if any(p.intersection(previous).area < 0.01 for p in parts):
                raise ValueError(f"Check support for a new island at layer {layer}")
            if current.difference(previous.buffer(0.185, quad_segs=3)).area > 0.0005:
                steep.append(layer)
        previous = current
    print(f"Checked {len(midplanes)} layers. No floating islands.")
    if steep:
        print("Inspect overhangs at layers", steep)
    else:
        print("No significant edge steps above 0.185 mm between layers.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--v1",
        action="store_true",
        help="Also check the unmodified V1 against the original 3MF",
    )
    args = parser.parse_args()
    mesh = cover.generate()
    print("X, Y, Z in mm", mesh.extents)
    if args.v1:
        compare_v1(mesh)
    check_layers(mesh)
