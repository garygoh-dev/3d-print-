# Marshall V2 · Front for the original Rituals backplate

[Marshall-Rituals-P2S.3mf](print/Marshall-Rituals-P2S.3mf) contains the models, Bambu Studio settings and sliced G-code for three plates. No replacement backplate or vent clip is needed.

![Front view of the black and white housing](views/front.png)

## Choose one front

| Plate | What to print | Studio estimate | PLA including purge |
| --- | --- | ---: | ---: |
| 1 | Both fit gauges | 19 min 34 s | 2.50 g |
| 2 | Snug front if the one-hole gauge fits | 2 h 36 min 20 s | 46.55 g |
| 3 | Front with 0.64 mm more clearance if the two-hole gauge fits | 2 h 36 min 32 s | 46.56 g |

1. Print **plate 1**. Remove the vent clip for the fit check. Hold the original backplate and refill together with the foil still on. Try the two-hole gauge across a straight section of the side rails. Use gentle pressure and keep fingers off the membrane.
2. If the plate rocks or slips, release a catch and try the one-hole gauge. Choose the gauge that holds the plate flat without crushing the refill. If neither works, stop and measure the stack before printing a housing.
3. Print **only plate 2 or plate 3**. The gauges carry the holes that identify the fit. Both full fronts look the same from the outside.

[Gauge preview](views/fit.png) · [Gauge first layer](views/Gauge-layer.png) · [Front first layer](views/First-layer.png)

## Assembly

![Back of the printed front showing the tray and four catches](views/rear.png)

Place the housing face down with the controls at the top. Seat the raised part of the cartridge in the recess with the foil facing up. Set the spring end of the original grille into the left recess. The wider tab end sits on the right. Thread the foil tab through the original grille. Press the two long edges under the four catches. Check that the plate is flat and the membrane is clear before peeling the strip. Refit the original vent clip.

Check the grip over a soft surface before mounting. To remove the grille, ease the two catches along one long edge outward and lift that edge. Stop if any part slips, cracks, bows, marks the refill or obstructs the vent.

## Printer setup

The stored slice uses a Bambu Lab P2S, standard 0.4 mm nozzle, textured PEI plate and Bambu PLA Basic. Assign black or charcoal to filament 1 and Jade White to filament 2. The first layer is 0.20 mm, followed by 0.16 mm layers. The model uses three walls, 15% infill and no supports. Keep it face down at 100%. Re-slice for a different machine, build surface, nozzle or material.

Use PLA for bench testing. For a hot car, select a heat-resistant material, follow the supplier's printing guidance and repeat the fit test. No physical print, in-car heat test or airflow measurement has been recorded.

## Design record

The earlier [V1](../v1/Assembly.md) uses a separate grille held by a printed rear plate. V2 combines the shell and grille in one housing and reuses the four catches from the [Wire design](../wire/). The white script and stripe sit flush against the print bed. The white controls are decorative. Both fronts have 62 open holes and 217 shallow recesses. The openings along the outer rows leave an air path around the refill.

The housing is 90 × 43.16 mm including feet and controls. The depths are 15.04 and 15.68 mm. The cartridge pocket is 64.21 × 14.90 × 6.08 mm. These are CAD dimensions. The stock plate and cartridge dimensions are estimates. The simplified fit check showed 0.37 mm³ of overlap at the snug catches and none at the taller catches. The gauges check the long edges only. Confirm the ends and all four catches on the finished print.

Bambu Studio estimated 41 colour changes per front. The final slice uses Arachne walls and a slower first layer to separate the inlaid stripe from the last row of grille holes. The first-layer diagrams approximate the toolpaths as seen from the finished face.

## Files and verification

- [Editable model and rebuild steps](source/) and [print-oriented STL files](stl/). Pair Charcoal1 or Charcoal2 with Jade as parts of one object. Combined1 and Combined2 are single-colour alternatives. Inlay and Controls are already included in Jade.
- [Geometry checks](tests/geometry.txt) and [Bambu Studio slice report](tests/slice-report.json). The slicer returned success for all three plates. Each plate has its own G-code and checksum inside the 3MF.
- [SHA-256 checksums](tests/SHA256SUMS) cover the delivered 3MF and individual STLs. From this folder run `sha256sum -c tests/SHA256SUMS` to check the saved copies.

For the next revision, record the gauge that fits, the measured plate and rim thickness, clearance at both ends, how the catches release and any movement after assembly.
