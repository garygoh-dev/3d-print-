"""Construct a small joined script badge as millimetre outlines for the grille.

The custom Bézier contours are drawn on a common baseline with the fine
strokes and counter openings tuned for FDM. Export is Cartesian, Y up.
"""

import json, math
from pathlib import Path
from svgpathtools import parse_path
from shapely.geometry import Polygon, mapping
from shapely.affinity import scale, translate
from shapely.ops import unary_union
from shapely.geometry.polygon import orient

WIDTH = 42.5


def contour(d):
    points = []
    for curve in parse_path(d):
        n = max(1, math.ceil(curve.length() / 0.60))
        for i in range(n):
            t = curve.point(i / n)
            points.append((t.real, t.imag))
    s = Polygon(points)
    if not s.is_valid:
        print("clean outline", s.bounds)
        s = s.buffer(0)
    return s


cap_m = contour("""M 77 266
 C 69 263 65 268 65 274
 C 65 285 79 285 86 278
 C 99 265 110 225 133 192
 C 136 187 144 191 142 196
 C 135 214 129 232 128 248
 Q 153 210 175 191
 C 178 188 183 192 181 196
 C 161 227 144 257 144 274
 C 144 288 156 282 166 271
 L 172 279
 C 164 286 158 292 148 292
 C 134 292 132 285 135 260
 Q 125 280 114 291
 C 112 294 106 292 107 288
 Q 114 262 115 250
 C 103 278 94 292 75 292
 C 46 292 49 252 76 258
 C 83 259 82 267 77 266 Z""")
lower_a = contour("""M 163 275
 C 166 258 191 237.9 203 248.4
 C 206 244 217 246 214 252
 L 201 277
 Q 201 280 209 273
 L 213 278
 Q 196 300 188 288
 C 173 297 159 291 163 275 Z""") - contour("""M 174 277
 C 178 263 193 250 197 254
 C 201 258 192 279 179 282
 Q 172 284 174 277 Z""")
lower_r = contour("""M 201 279
 Q 212 269 224 249
 C 213.5 237 219.6 221.5 231 221.5
 C 246.8 221.5 247.4 237 238 247
 L 243 246
 C 249 245 250 252 246 256
 Q 228 277 230 282
 Q 232 285 249 272
 L 254 279
 C 246 286 233 296 224 291
 C 215 286 219 274 235 255
 L 231 255
 Q 223 273 204 285 Z""") - contour(
    """M 231 244 C 226 240 226 231 232 231 C 238 231 237 238 231 244 Z"""
)
lower_s = contour("""M 243 277
 L 273 242
 C 277 238 285 242 282 247
 L 275 257
 Q 279 266 278 272
 L 296 259
 L 298 270
 C 288 275 272 292 259 292
 Q 248 292 243 277 Z""") - contour(
    """M 255 277 L 264 266 Q 269 282 261 284 Q 255 284 255 277 Z"""
)
lower_h = contour("""M 279 286 L 311 216
 C 313 211 324 213 322 219
 L 308 250
 C 324 238 329 254 322 266
 L 315 279
 Q 317 281 328 271
 L 333 279
 C 317 292 312 296 304 289
 Q 299 285 305 274
 L 313 259
 C 315 255 308 260 302 266
 L 290 290 C 288 295 276 293 279 286 Z""")
last_a = translate(lower_a, 161, 0)
last_join = contour("""M 364 278 L 380 265 L 384 275 L 367 286 Z""")
lower_l = contour("""M 374 273
 C 383 247 410 214 423 214
 C 433 214 429 226 423 237
 Q 412 255 386 272
 C 382 286 392 286 405 271
 L 410 279
 C 391 300 369 296 374 273 Z""") - contour(
    """M 393 256 C 397 244 412 226 419 225 C 416 236 404 249 393 256 Z"""
)
end = contour("""M 403 273
 C 412 247 439 214 452 214
 C 462 214 458 226 452 237
 Q 441 255 415 272
 C 411 288 422 286 436 267
 C 441 262 446 267 442 273
 C 424 301 397 297 403 273 Z""") - contour(
    """M 422 256 C 426 244 441 226 448 225 C 445 236 433 249 422 256 Z"""
)

end = translate(end, 2.5, 0)


def badge(width=WIDTH):
    shape = unary_union(
        [cap_m, lower_a, lower_r, lower_s, lower_h, last_a, last_join, lower_l, end]
    )
    # Ease the sharpest inward intersections and point ends.
    shape = shape.buffer(1.6).buffer(-1.6).buffer(-1.15).buffer(1.46)
    xmin, ymin, xmax, ymax = shape.bounds
    shape = translate(shape, -0.5 * (xmin + xmax), -0.5 * (ymin + ymax))
    k = width / (xmax - xmin)
    shape = scale(shape, k, -k, origin=(0, 0)).simplify(0.012, preserve_topology=True)
    assert shape.is_valid and shape.geom_type == "Polygon"
    xmin, ymin, xmax, ymax = shape.bounds
    shape = translate(shape, -0.5 * (xmin + xmax), -0.5 * (ymin + ymax))
    return orient(shape, sign=1)


if __name__ == "__main__":
    p = badge()
    print(p.bounds, len(p.interiors), p.area, len(p.exterior.coords))
    for i in p.interiors:
        print(i.bounds, Polygon(i).area)
    for radius in [0.31, 0.37, 0.41, 0.43, 0.46]:
        eroded = p.buffer(-radius)
        print(
            radius,
            "islands",
            [
                (round(g.area, 2), [round(i, 2) for i in g.bounds])
                for g in getattr(eroded, "geoms", [eroded])
            ],
        )
    Path("badge.json").write_text(json.dumps(mapping(p)), encoding="utf-8")
    # Technical flat projection of the printable silhouette.
    Path("badge.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-23 -7 46 14" width="1380" height="420"><rect x="-23" y="-7" width="46" height="14" fill="#15191C" /><g transform="scale(1,-1)">'
        + p.svg(fill_color="#DEBD73", opacity=1)
        .replace('stroke-width="2.0"', 'stroke-width="0"')
        .replace('stroke="#555555"', 'stroke="none"')
        + "</g></svg>",
        encoding="utf-8",
    )
