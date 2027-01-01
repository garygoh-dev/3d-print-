# Xiaomi A1 TV remote battery cover

**V1 · 1 January 2027 · Awaiting a physical fit test**

[Open the Bambu Studio project](Xiaomi-A1-Remote-Cover-P2S-v1.3mf) · [Editable model](cover.py) · [Geometry checks](check.py)

This is a replacement for a missing battery door. The borrowed original was photographed on a cutting mat. The exact remote part number is unknown. Compare the clip layout before using this model on another remote.

![Outside and inside of the same one-piece cover](Xiaomi-A1-Remote-Cover-v1-Preview.png)

## Print V1

Open the 3MF as a project in Bambu Studio. Select the correct spool and slice the plate. Keep the closed end on the bed at 100% scale. The preview shows two views of one part.

| Setting | V1 |
| --- | --- |
| Printer and nozzle | Bambu Lab P2S, 0.4 mm |
| Filament and bed | Charcoal PLA Basic, textured PEI |
| Layers | 0.20 mm first layer, then 0.12 mm |
| Walls and infill | 3 walls, 100% rectilinear |
| Adhesion and supports | 5 mm outer brim, supports off |
| Estimated material | About 7 g for the part, excluding the brim |

## What the photos show

[Five reference photos](reference-photos/v1/) document the borrowed cover and the cutting mat used for V1. Open a photo to inspect the original detail.

| View | What to check |
| --- | --- |
| [Inside](reference-photos/v1/IMG_4238.jpeg) | Four side catches, two rear tabs, ribs and centre fin |
| [Outside](reference-photos/v1/IMG_4239.jpeg) | Outline, rounded corners and thumb groove |
| [Open end](reference-photos/v1/IMG_4240.jpeg) | Front curve, wall thickness and clip profiles |
| [Closed end](reference-photos/v1/IMG_4241.jpeg) | Rear curve and lower lip |
| [Cutting mat](reference-photos/v1/IMG_4242.jpeg) | Scale, with 10 mm between major grid lines |

The camera was level. The raised edges still appear larger than the grid underneath. The estimates below allow for that difference. The two plan views gave different length estimates, so V1 uses a value between them.

All dimensions are in millimetres. Measure along the cover from the straight, open end towards the rounded, closed end. A clip gap is the clear span between the opposite tips.

| Feature | Photo estimate | V1 model |
| --- | ---: | ---: |
| Length | 58.4 to 59.3 | 58.88 |
| Width at the open end | 42.6 | 42.51 |
| Width just before the rear corners | 42.4 | 42.33 |
| Overall depth at the open end | 11.2 | 11.49 |
| Maximum depth at the closed end | 13.5 | 13.55 |
| Outer radius at the open end | 34.2 | 34.38 |
| Outer radius at the closed end | 32.7 | 32.92 |
| Thumb groove length | 10.35 | 10.24 |
| Front clip gap | 34.3 | 34.68 |
| Middle clip gap | 36.4 | 36.92 |
| Front clips along the cover | 1.0 to 5.1 | 0.97 to 4.97 |
| Middle clips along the cover | 32.0 to 38.3 | 32.05 to 38.23 |
| Rear tab spacing, centre to centre | 26.8 | 26.76 |

The front clips reach about 0.19 mm less per side than the photo estimate. The middle clips reach about 0.26 mm less per side. This gives the first print some clearance and could leave it loose. V1 tapers the clips and corner edges to print upright without supports.

The roof is 1.58 mm thick, the side rails 1.46 mm and the closed end 1.64 mm. Those are design choices. The photos do not establish the exact clip heights, the shape of the front locking recesses or the clearance between the ribs and the batteries.

## First fit and next revision

1. Remove the brim. With the batteries out, align the tabs and try sliding the cover home gently. Stop if it binds. Record where it stops and whether both sides sit flush.
2. Check whether the cover stays latched and can slide off again. If the shell fits but the catches feel loose, adjust only the affected pair.
3. Refit the batteries and repeat. If the cover now sits proud, check the ribs and centre fin for contact.
4. For the next revision, record the material, the measured print dimensions and the fit result. An overhead view of the empty compartment and a side view of the slots with a ruler at rail height would settle the remaining fit questions.

## Rebuild or adjust the model

Run these commands in this directory with Python 3.12. The versions used for V1 are in [requirements.txt](requirements.txt).

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python check.py --v1
.venv/bin/python cover.py
```

The first check compares the generated mesh to the archived 3MF after accounting for its placement on the plate. The V1 check matched all 34,420 triangles within 0.00001 mm. The mesh was one closed solid. The layer check found no floating sections across 490 layers. Physical retention and battery clearance remain untested.

Edit the parameters at the top of [cover.py](cover.py). The model uses X across the case, Y through its depth and Z up from the closed end. Feature positions use `s = L - Z`, measured from the open edge.

| Parameter | Effect |
| --- | --- |
| `FRONT_EXTENSION` | Increasing by 0.10 mm moves both front tips inwards, narrowing the gap by 0.20 mm. |
| `MIDDLE_EXTENSION` | Same adjustment for the middle pair. |
| `REAR_KEY_CENTRE` | Distance from the centre line to either rear tab. |
| `T`, `RAIL`, `END` | Thickness of the roof, side walls and end wall. |

After a change, run `.venv/bin/python check.py` without `--v1` to inspect the new layers. Run `.venv/bin/python cover.py` to write `build/cover.stl`. The STL carries the geometry only. Use the V1 project settings in Bambu Studio, replace the old mesh and save a new numbered 3MF. Keep the V1 file for comparison.
