# V1 · Design and print record

[Back to the project and assembly instructions](../../README.md)

## Design decisions

- The initial idea was a wire front for the wooden Rituals holder. Moving to a miniature speaker made room for a vented backplate and a replaceable clip. Only the intact cartridge carries over.
- The decorative controls are fixed. The raised script, stripe and controls share one accent filament. Jade White was chosen to use the available filament. The earlier brass finish remains an option.
- The rear grille has 46 air slots. Two outer rows give air a path around the refill. The front has 120 through-holes and 159 shallow recesses that hide the cartridge. The clip base stays inside the backplate, with two stops to keep it clear of the membrane.
- A replaceable clip lets the user adjust the grip without reprinting the cabinet. A spent refill comes out through the back once both side catches are released.

## Print files

| File | Use |
| --- | --- |
| [Marshall-Jade-White.3mf](print/Marshall-Jade-White.3mf) | Current two-colour plate with all three clip sizes |
| [MINI-Fit.3mf](print/MINI-Fit.3mf) | Backplate and clips for a first fit test |
| [Marshall-Face.3mf](print/Marshall-Face.3mf) | Cabinet and front grille after the fit test. Remap the brass accent to Jade White |
| [MINI-Clip-Test.3mf](print/MINI-Clip-Test.3mf) | Clips only |
| [Marshall-MINI.3mf](print/Marshall-MINI.3mf) | Original [brass version](views/Marshall-Brass.png) |
| [Marshall-Low-Waste.3mf](print/Marshall-Low-Waste.3mf) | Charcoal dials with a second colour on the lettering and stripe |
| [Marshall-Mono.3mf](print/Marshall-Mono.3mf) | Single colour |
| [STL files](stl/) | Six individual print-oriented parts in millimetres |

## Checks and open measurements

The cabinet measures 90 × 43.16 × 16.32 mm including feet and controls. The clip brings the full depth to 41.66 mm. The estimated cartridge includes a 0.42 mm rim and a raised pocket about 61.8 × 12.2 mm.

All seven 3MF layouts passed mesh and spacing checks. The rebuilt models matched the stored mesh, placement and material data after accounting for automatically generated object identifiers. Digital checks covered all three clips, the estimated refill, clip insertion and grille placement. The estimated straight-through opening is about 153 mm². Actual airflow remains unmeasured.

No physical print was tested. For the next revision, record the refill rim and pocket dimensions, slat thickness, selected dot count, latch fit and any rattling. Check loaded grip and clearance before use.

## Rebuild

Run from this folder with Python 3.12 in a virtual environment. Generated files stay inside the source folder so the saved print files remain unchanged.

```sh
cd source
python -m pip install -r requirements.txt
python Cabinet.py
python plate.py
python tests.py
python qa.py
```

[Cabinet.py](source/Cabinet.py) defines the shell, grille, plate and clip profiles. [plate.py](source/plate.py) builds the print layouts. To change the lettering, run [badge.py](source/badge.py) before Cabinet.py. It regenerates badge.json. The optional Blender commands below render the two finishes from the generated meshes.

```sh
blender -b -P jade.py -- Marshall-Jade-White 14
blender -b -P render.py -- front 32
blender -b -P render.py -- rear 16
blender -b -P render.py -- explode 18
```

## References

- [Rituals refill instructions](https://www.rituals.com/en-gb/the-ritual-of-yozakura-refill-car-air-freshener-1121076.html)
- [Marshall Stanmore III design reference](https://www.marshall.com/gg/en/product/stanmore-iii?color=black)
- [Rituals holder by Avast on MakerWorld](https://makerworld.com/en/models/1583234-rituals-car)
- [Related holder on Cults](https://cults3d.com/en/3d-model/various/rituals-car-parfum)
- [Prusa ASA printing and ventilation guidance](https://help.prusa3d.com/article/asa_1809)
