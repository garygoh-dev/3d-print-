"""Parametric Xiaomi A1 remote battery cover, in millimetres.

X is transverse. Y points out through the curved grip. Z is the print axis,
starting at the closed end on the bed. Stations s = L - Z run from the open
edge towards the closed end, matching the measurements in the README.
"""

import math as m
from pathlib import Path

import numpy as np
import trimesh as tm
from manifold3d import Error, Mesh64, OpType, triangulate
from manifold3d import Manifold as Solid

# V1 settings. The length is a 0.20 mm first layer plus 489 layers at 0.12 mm.
L = 58.88
W0, W1 = 42.52, 42.32  # nominal widths at open and closed ends
H0, H1 = 11.32, 12.02  # crown heights above side datum
R0, R1 = 34.38, 32.92  # transverse radii
T, RAIL, END = 1.58, 1.46, 1.64  # roof, side and closed-end wall thicknesses
RPLAN = 4.94  # plan radius of the two closed corners
DRAFT = 0.032  # inward slope of each side
SAG = 1.53  # extra drop of the lower lip at the centre of the cap

# Positive changes extend each catch inward. Adjust one pair at a time.
FRONT_EXTENSION = 0.0
MIDDLE_EXTENSION = 0.0
REAR_KEY_CENTRE = 13.38


def interp(z, a, b):
    return b + (a - b) * max(0, min(z / L, 1))


def radius(z):
    return interp(z, R0, R1)


def height(z):
    return interp(z, H0, H1)


def half(z):
    return interp(z, W0, W1) / 2


def crown(x, z, t=0):
    return height(z) - radius(z) + np.sqrt((radius(z) - t) ** 2 - np.asarray(x) ** 2)


def low(x):
    return -SAG * (1 - (np.asarray(x) / (W1 / 2 - 0.15)) ** 2)


def arc2(P, Q, C, n):
    """Sample the quadratic roundover from P to Q through control point C."""
    t = np.linspace(0, 1, n + 1)[1:, None]
    return (
        (1 - t) ** 2 * np.asarray(P)
        + 2 * t * (1 - t) * np.asarray(C)
        + t**2 * np.asarray(Q)
    )


def sweep(rings):
    """Loft equal-length rings along Z and triangulate the two end caps."""
    rings = np.array(rings, dtype=np.float64)
    N, n, _ = rings.shape
    assert np.allclose(rings[:, :, 2], rings[:, 0:1, 2])
    assert (np.diff(rings[:, 0, 2]) > 0).all()
    xy = rings[0, :, :2]
    if (
        np.cross(np.c_[xy, xy[:, 0] * 0], np.c_[np.roll(xy, -1, axis=0), xy[:, 0] * 0])[
            :, 2
        ].sum()
        < 0
    ):
        rings = np.ascontiguousarray(rings[:, ::-1])
    f1 = triangulate([np.ascontiguousarray(rings[0, :, :2])], 1e-9, False)[:, ::-1]
    f2 = (
        triangulate([np.ascontiguousarray(rings[-1, :, :2])], 1e-9, False) + (N - 1) * n
    )
    i = np.arange((N - 1) * n)
    j = i + 1 - (i % n == n - 1) * n
    faces = np.ascontiguousarray(
        np.vstack([f1, np.c_[i, j, j + n], np.c_[i, j + n, i + n], f2]), dtype=np.uint64
    )
    obj = Solid(Mesh64(np.ascontiguousarray(rings.reshape(-1, 3)), faces))
    assert obj.status() == Error.NoError and obj.volume() > 0, (
        obj.status(),
        obj.volume(),
    )
    return obj


def cap_side(z, inside):
    r = RPLAN
    if inside:
        dx = RAIL
        r = r - RAIL
        u = max(0, z - END)
        if u >= r:
            return half(z) - dx
        return half(z) - dx - r + m.sqrt(max(0, r**2 - (r - u) ** 2))
    if z >= r:
        return half(z)
    # Short tangent supports the first layers of each rounded corner.
    k = 1.30
    zt = r * (1 - k / m.sqrt(1 + k**2))
    if z < zt:
        return (
            half(z)
            - r
            + r * (m.sqrt(1 + k**2) - k)
            + k * z
            + 0.102 * max(0, 1 - z / 0.37)
        )
    return half(z) - r + m.sqrt(max(0, r**2 - (r - z) ** 2))


def section(z, inside):
    w = cap_side(z, inside)
    r = radius(z)
    y0 = height(z) - r
    r -= T * int(inside)
    fillet = 0.51 if inside else 0.88
    d = DRAFT
    # Circular shoulder fillets tangent to the drafted side and the crown.
    q = w - fillet * m.sqrt(1 + d * d) - d * y0
    h = m.sqrt((r - fillet) ** 2 * (1 + d * d) - q * q)
    xc = (q - d * h) / (1 + d * d)
    yc = (q * d + h) / (1 + d * d)
    a = m.atan2(yc, xc)
    b = m.atan(d)
    theta = np.linspace(b, a, 11)
    xs = xc + fillet * np.cos(theta)
    ys = yc + fillet * np.sin(theta) + y0
    if inside:
        # The cutter extends through the open side.
        pp = [(w + 2.6 * d, -2.6)]
    else:
        t = 0.19
        xe = w - t
        yb = low(xe)
        pp = [(xe, yb)]
        pp.extend(
            arc2(pp[0], (w - d * (yb + 0.21), yb + 0.21), (w - d * yb, yb + 0.029), 5)
        )
    pp.extend(zip(xs, ys))
    arc = np.linspace(a, m.pi / 2, 91)[1:]
    pp.extend(zip(r * np.cos(arc), y0 + r * np.sin(arc)))
    pp.extend([(-x, y) for x, y in reversed(pp[:-1])])
    if not inside:
        xx = np.linspace(-xe, xe, 113)[1:-1]
        pp.extend(zip(xx, low(xx)))
    return [(x, y, z) for x, y in pp]


def shell():
    zz0 = np.unique(
        np.r_[
            0,
            0.2,
            0.37,
            0.5,
            0.8,
            RPLAN * (1 - 1.3 / m.sqrt(1 + 1.3**2)),
            np.linspace(1.05, RPLAN, 42),
            np.linspace(RPLAN, L, 24),
        ]
    )
    body = sweep([section(z, False) for z in zz0])
    zz1 = END + (RPLAN - RAIL) * (1 - np.cos(np.linspace(0, m.pi / 2, 51)))
    vv = np.r_[zz1, np.linspace(zz1[-1], L + 0.2, 24)[1:]]
    inner = sweep([section(z, True) for z in vv])
    return (body - inner).simplify(0.001)


def softrect(xa, xb, ya, yb, b, z, n=4):
    """Rounded rectangle in a single layer."""
    b = min(b, (xb - xa) / 2 * 0.90, (yb - ya) / 2 * 0.9)
    ring = []
    for i, (x, y) in enumerate(
        [(xb - b, yb - b), (xa + b, yb - b), (xa + b, ya + b), (xb - b, ya + b)]
    ):
        for ang in np.linspace(0, 0.5 * m.pi, n + 1) + i * m.pi / 2:
            ring.append((x + b * m.cos(ang), y + b * m.sin(ang), z))
    return ring


def ribs():
    out = []
    # Cross ribs follow the crown. Taper the underside for printing upright.
    for s, extent, rise, dz in [
        (39.74, 8.82, 0.76, 1.07),
        (19.15, 8.03, 0.84, 1.15),
        (2.575, 5.15, 0.69, 1.04),
    ]:
        rings = []
        for u, ramp, wd in [
            (0, -0.06, -0.33),
            (0.635, 1.0, 0),
            (0.854, 1.0, 0),
            (1.0, 0.85, -0.11),
        ]:
            z = L - s + dz * (u - 0.5)
            xx = np.linspace(-extent - wd, extent + wd, 60)
            high = crown(xx, z, T - 0.27)
            depths = np.minimum(1, 0.5 + (extent + wd - np.abs(xx)) / 0.87)
            yl = crown(xx, z, T + rise * ramp * depths)
            rings.append(
                [(x, y, z) for x, y in zip(xx, yl)]
                + [(x, y, z) for x, y in zip(xx[::-1], high[::-1])]
            )
        out.append(sweep(rings))
    # Three ribs back the external thumb groove.
    for x in [-2.65, 0, 2.65]:
        w = 0.77 if x == 0 else 0.70
        h = 1.26 if x == 0 else 1.05
        rings = []
        for s, u in [
            (19.38, 0.06),
            (18.96, 0.74),
            (18.55, 1.0),
            (3.19, 1.0),
            (2.68, 0.62),
            (2.46, 0.09),
        ]:
            z = L - s
            yy = crown(x, z, T)
            rings.append(softrect(x - w / 2, x + w / 2, yy - u * h, yy + 0.27, 0.12, z))
        out.append(sweep(rings))
    # Centre fin and its two buttresses.
    rings = []
    for s, depth, w in [
        (34.65, -0.02, 1.12),
        (33.80, 1.12, 1.04),
        (32.80, 2.36, 0.94),
        (32.5, 2.52, 0.93),
        (26.06, 2.52, 0.93),
        (25.7, 2.44, 0.95),
        (24.5, 0.52, 0.99),
        (24.35, -0.05, 0.99),
    ]:
        z = L - s
        yy = crown(0, z, T)
        rings.append(softrect(-w / 2, w / 2, yy - depth, yy + 0.27, 0.15, z))
    out.append(sweep(rings))
    for s in (26.48, 32.1):
        rings = []
        for u, reach, d in [
            (0, 0.47, 0.20),
            (0.54, 1.07, 0.77),
            (0.83, 1.1, 1.04),
            (1, 0.85, 0.81),
        ]:
            z = L - s + 1.17 * (u - 0.5)
            yy = crown(0, z, T)
            rings.append(softrect(-reach, reach, yy - d, yy + 0.23, 0.14, z))
        out.append(sweep(rings))
    return out


def thumb():
    """Cutter for a rounded recess 0.36 mm below the curved exterior."""
    rings = []
    for theta in np.linspace(-m.pi / 2, m.pi / 2, 35):
        z = L - 7.55 + 0.64 * m.sin(theta)
        extra = 0.64 * m.cos(theta)
        xs = np.linspace(-4.53 - extra, 4.53 + extra, 73)
        radial = np.hypot(np.maximum(np.abs(xs) - 4.53, 0), z - (L - 7.55))
        dep = np.interp(
            radial, [0, 0.31, 0.4, 0.60, 0.64], [0.36, 0.36, 0.32, 0.005, -0.09]
        )
        y = crown(xs, z)
        rings.append(
            [(x, yl, z) for x, yl in zip(xs, y - dep)]
            + [(x, yl, z) for x, yl in zip(xs[::-1], y[::-1] + 0.45)]
        )
    return sweep(rings)


def tabs():
    """Build three catches on the right and reflect them across the centre."""
    one = []
    x = REAR_KEY_CENTRE
    rr = []
    for z, hw, y0, y1, rad in [
        (END - 0.31, 1.65, -0.34, 1.00, 0.15),
        (END, 1.60, -0.34, 0.98, 0.15),
        (END + 0.21, 1.55, -0.33, 0.90, 0.15),
        (END + 1.15, 1.49, -0.31, 0.88, 0.14),
        (END + 1.40, 1.34, -0.20, 0.72, 0.12),
    ]:
        rr.append(softrect(x - hw, x + hw, y0, y1, rad, z))
    one.append(sweep(rr))

    # The ramp starts in the side wall. Adjust the reach at the tip only.
    rr = []
    for s, x0, b, t in [
        (38.27, 19.76, 0.12, 0.91),
        (38.14, 19.58, 0.058, 1.04),
        (37.35, 18.53, 0.045, 1.12),
        (37.24, 18.46, 0.045, 1.12),
        (32.98, 18.46, 0.045, 1.12),
        (32.82, 18.55, 0.065, 1.075),
        (32.11, 19.50, 0.115, 0.97),
        (32.03, 19.77, 0.14, 0.89),
    ]:
        if x0 < 19.0:
            x0 -= MIDDLE_EXTENSION
        rr.append(softrect(x0, 20.16, b, t, 0.12, L - s))
    one.append(sweep(rr))

    # Front clips have a small pocket under their noses.
    rr = []
    for s, x0, b, t in [
        (4.99, 19.78, 1.01, 2.13),
        (4.82, 19.54, 0.99, 2.14),
        (3.35, 17.44, 0.98, 2.14),
        (3.16, 17.34, 0.98, 2.14),
        (2.30, 17.34, 0.98, 2.14),
        (2.15, 17.46, 1.02, 2.08),
        (1.05, 19.49, 1.09, 1.98),
        (0.94, 19.85, 1.18, 1.86),
    ]:
        if x0 < 19.0:
            x0 -= FRONT_EXTENSION
        rr.append(softrect(x0, 20.15, b, t, 0.14, L - s))
    lug = sweep(rr)
    void = sweep(
        [
            softrect(
                16.46 - FRONT_EXTENSION, u - FRONT_EXTENSION, 0.80, v, 0.106, L - s
            )
            for s, u, v in [
                (4.55, 18.26, 1.18),
                (4.31, 18.28, 1.34),
                (3.24, 18.28, 1.32),
                (3.07, 18.23, 1.27),
                (2.24, 17.32, 0.92),
            ]
        ]
    )
    one.append(lug - void)
    return one + [obj.mirror((1.0, 0.0, 0.0)) for obj in one]


def generate():
    shell_main = shell()
    features = tabs() + ribs()
    union = Solid.batch_boolean([shell_main] + features, OpType.Add)
    result = (union - thumb()).simplify(0.0014).remove_degenerates()
    if result.status() != Error.NoError:
        raise ValueError(f"Geometry failure: {result.status()}")
    raw = result.to_mesh64()
    v = np.array(raw.vert_properties[:, :3])
    f = raw.tri_verts.astype(np.int32)
    # Preserve the flat printing face and the end planes after simplification.
    v[abs(v[:, 2]) < 0.003, 2] = 0.0
    v[abs(v[:, 2] - L) < 0.004, 2] = L
    v[abs(v[:, 2] - END) < 0.003, 2] = END
    v = np.round(v, 7)
    obj = tm.Trimesh(vertices=v, faces=f, process=False)
    if not (obj.is_volume and obj.euler_number == 2 and obj.body_count == 1):
        raise ValueError("Expected a single closed shell")
    return obj


if __name__ == "__main__":
    body = generate()
    build = Path(__file__).resolve().parent / "build"
    build.mkdir(exist_ok=True)
    output = build / "cover.stl"
    # Match the V1 plate rotation so a replacement has its seam on the inside.
    body.apply_transform(np.diag([-1, -1, 1, 1]))
    body.export(output)
    print(f"Saved {output.name}. {len(body.faces)} triangles, {body.volume:.3f} mm³.")
    print("X, Y, Z in mm", body.extents)
