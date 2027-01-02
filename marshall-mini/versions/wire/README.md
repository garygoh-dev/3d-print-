# Wire v1

Historical prototype. For the current Marshall front that reuses the Rituals backplate and clip, see [Marshall V2](../v2/).

An open-front housing for the Rituals car air freshener with a removable rear grille and separate vent clip. This is a prototype. No physical fit, airflow, chemical compatibility or hot-car tests have been done.

## Start here

Open Wire-Guide.pdf for the rear view and assembly steps. The wooden shell comes off. Keep the original grid, vent clip and sealed refill. Use only an intact cartridge.

1. Print the two small gauges in Wire-Fit.3mf. Check a straight section of the original plate with the rim of the refill under it. Try the two-hole gauge first. If it has play, try the one-hole gauge. Choose the one that closes with light pressure and holds the plate flat. Release a catch with your fingernail before lifting out the plate.
2. Print the matching housing only. The holes identify the gauges. Both housings have the same face.
3. Check all four catches and both end clearances before peeling the foil. The housing holds the plate by the long edges. The original end latch does not need to click. To remove the plate, gently release the two catches on one long edge, lift that edge and ease the other edge out.
4. With the clip fitted, check retention by hand over a soft surface. Check the vent still moves freely and the unit sits clear of controls. Stop if it comes loose, warps or presses into the cartridge.

## Print

The 3MF files are in millimetres and contain geometry only. Import into Bambu Studio and select the P2S, 0.4 mm nozzle and matching material. Use 100% scale, 0.16 mm layers, three walls and about 20% infill. Start with supports off. The front grille goes on the bed. Keep the model in the supplied orientation. Check the first layer and the bridges under the refill tray in the slicer. Use PLA for indoor fit tests only. For a car trial use ASA with suitable exhaust ventilation, following the material supplier's instructions. Recheck the fit in the chosen material.

## Design dimensions

| Part | Outside in mm | Catch height above the rim seat |
| --- | --- | --- |
| Wire-01, one-hole gauge | 89 × 31 × 15.04 | 2.68 mm to the crest reference |
| Wire-02, two-hole gauge | 89 × 31 × 15.68 | 3.32 mm to the crest reference |

The sloping catch faces make the usable gap depend on plate width. These are design dimensions, not measured original parts. The assumed plate body is about 18 mm wide, widening to about 21 mm at the foil end. The recess for the raised blister is 64.21 × 14.90 × 6.08 mm, with rounded corners. If the refill sits high, the spring bottoms out, or the retaining fingers do not fully engage, do not force them.

Twenty-one curved ribs form 22 front openings. Two open side passages route air around the sealed refill. The central tray conceals the cartridge. The mesh has about 207 mm² of clear, straight-through projected area in the two side strips alone. This is a geometric check only. The airflow depends on the vent, clip position and installed cartridge.

## Files

- Print contains the three geometry-only 3MFs.
- CAD contains STEP solids and STL meshes for both housings, plus the gauge meshes.
- Source includes the original parametric CadQuery construction. In a clean working folder run Wire.py, gauge.py and export.py in that order. The scripts write the STL, STEP and 3MF files to the current folder. Packages used include CadQuery 2.7, trimesh 5.2.6, NumPy and lib3mf 2.5. Rebuild and retest both gauges after changing a catch.
- The rendered preview shows the empty housing. The two variants look alike from the front.

## Design references

- [Rituals cartridge and grid instructions](https://www.rituals.com/en-gb/the-ritual-of-yozakura-refill-car-air-freshener-1121076.html)
- [Original parts photographed from the rear](https://www.jumbo.ch/de/velo-mobilitaet/autozubehoer/zubehoer-innen/lufterfrischer/rituals-autoparfuem-karma--6-gramm/p/7389928)
- [Avast's Rituals Car on MakerWorld](https://makerworld.com/en/models/1583234-rituals-car)
- [M3D_OOS134's compatible holder dimensions](https://cults3d.com/en/3d-model/various/rituals-car-parfum)
- [Bambu Lab ASA data sheet](https://store.bblcdn.eu/s8/default/cad72d633f104a1aa80dc6c5937cb642/Bambu_ASA_Technical_Data_Sheet.pdf)

This housing was drawn from scratch using published dimensions and visual estimates. The references do not verify that this design will fit any particular original backplate.
