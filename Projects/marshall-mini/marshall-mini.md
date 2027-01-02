---
type: project
created: "2027-01-02"
status: active
tags: [project]
---
# Marshall MINI Rituals holder

## Handoff

2027-01-03 · V3 vented. The [PLA 06 project](slicer/marshall-mini-v03-pla-06.3mf) and [six-view mockup](views/marshall-mini-v03-pla-06.png) are ready for a bench test. The [first documented V2 print](prints/unknown-date-marshall-mini-01.md) lost catches during cleanup. Do not mount that print. PLA 06 has passed digital checks only. Check all four catches and all three channels after cleanup, then try the original refill and grid without forcing them. Retention, fragrance delivery and heat resistance are unverified.

The [combined plate](#pla-06-with-a-yellow-funnel) passed a separate P2S re-slice with a prime tower. Check the first layer at the four clip tips and inspect the white script for colour carryover on the first physical print.

## PLA 06 with a yellow funnel

![Top view of the P2S plate with the Marshall at the front, the prime tower in the middle and the yellow funnel at the rear](views/marshall-mini-v03-pla-06-prime-tower.png)

The optional second object is the **Funnel** from [AI@GI@88’s Dry Pods model on MakerWorld](https://makerworld.com/models/3038428). The listing uses the Standard Digital File License and restricts redistribution. Supply your own copy of the funnel. Keep the combined 3MF, STL and toolpath local.

1. Export just the upright funnel as an STL in millimetres with the wide opening up. The reference mesh measures approximately 58.38 × 27.57 × 37.40 mm.
2. Use Python with NumPy and trimesh. From this project folder, run `python3 source/prime-plate.py funnel.stl` with your STL path. The [script](source/prime-plate.py) reads the original [PLA 06 holder](slicer/marshall-mini-v03-pla-06.3mf) and writes an unsliced project under `generated/`. Move any previous output aside before rerunning.
3. Open the generated 3MF as a project in Bambu Studio. Keep the saved layout and **By layer** sequence. Slice the plate and check the preview for the tower between the two objects. Map the three PLA Basic filaments to black, Jade White and yellow in that order.

The holder centre is at X95 Y65 mm and the funnel centre at X160 Y191 mm. The funnel uses two walls without supports or brim. The holder retains its four support blockers. The black-to-white flush is 670 mm³ at a multiplier of 1. Flushing into supports, infill and objects is disabled.

The reference slice has 234 layers, 135 filament changes and no plate warnings. All 27 changes into white use the tower before printing the holder. Estimated use is 47.19 g black, 24.33 g white and 40.77 g yellow, totalling 112.29 g in 6 h 25 min. Printing by object took an estimated 3 h 32 min and 57.74 g, but Studio omitted the tower in that test. Colour separation and clip durability still need physical checks.

## PLA 06 · Vented cradle

Open the 3MF as a project with its saved settings. One P2S plate holds the grille-up shell and a prime tower. Use a standard 0.4 mm nozzle, textured PEI, black PLA Basic in slot 1 and Jade White PLA Basic in slot 2. Assign those project filaments to the matching AMS colours. The first layer is 0.20 mm, then 0.16 mm. There are three walls, 15% Rectilinear sparse infill, Monotonic Line on top at 40 mm/s and Monotonic on the bottom.

- **Geometry.** Two ribs and the original end seats support the refill. Three channels measuring 4.65, 16.65 and 5.70 mm across connect the spaces above and below the refill to 31 newly opened grille recesses. The nominal depth below the old floor is 2.48 mm. The housing, lettering, end stops and snug catch profiles retain the V2 dimensions.
- **Fit.** The estimated refill body and rim clear the seated position in CAD. The estimated rectangular grid overlaps the four sloped catches by about 0.37 mm³ in total, the same as V2. Actual grid shape and catch flexibility remain unknown. The illustration shows the refill before the removable factory grid is attached. Use the [assembly sequence below](#assembly-with-intact-hooks) and verify the fit on the bench.
- **Cleanup.** Four support blockers separate the support base into three sections. Normal snug supports start on the plate with 2.6 mm first-layer clearance, a 0.24 mm top gap and two interface layers. The model uses a small 1.6 mm brim setting around the tips. The estimated minimum support-to-brim gap is 0.93 mm in the saved first layer. After cooling, release each section separately. The teal supports and orange brims in the mockup all print in black. Leave the black centres intact and stop if a catch flexes. Inspect the bridges and clear the channels of loose material.
- **Verification.** Bambu Studio 02.09.02.65 produced 94 layers and no plate warnings. The saved slice estimates 3 h 19 min 44 s and 53.00 g including purge. A fresh preset reload gave 3 h 18 min 15 s and 52.74 g with the same process settings. Both the saved and re-sliced projects have clear paths through all 31 new outlets and both ends of each channel. The arrows illustrate possible flow. No airflow or scent measurements have been taken. The stock AMS analysis message and headless preview limitations noted below apply here too.
- **Rebuild.** Run the [design script](source/marshall-mini-v03.py) with the [PLA 05 project](slicer/marshall-mini-v02-pla-05.3mf) as input and a new destination in the ignored generated folder. The script documents the Python dependencies and produces an unsliced project. Slice it in Studio. The supplied PLA 06 includes Studio's unmodified toolpath, custom CAD thumbnails and corrected tower area and layer height in the preview metadata.

## Earlier P2S projects · V2 snug

The [PLA 05 mockup](../../marshall-mini/versions/v2/views/Marshall-V2-PLA05-mockup.png) shows the original solid pocket floor. PLA 04 avoids support removal. Neither PLA 04 nor PLA 05 has been physically tested.

| File | Orientation and cleanup | Studio estimate with purge |
| --- | --- | --- |
| [PLA 04](slicer/marshall-mini-v02-pla-04.3mf) | Grille down. No supports or brims. Textured PEI leaves its pattern on the face. | 2 h 36 min · about 46.5 g |
| [PLA 05](slicer/marshall-mini-v02-pla-05.3mf) | Grille up. Three separate support sections and a small brim per catch. | 3 h 16 min · 53.86 g |

Open as a project and retain the saved settings. Both use one plate, the same snug shell, a 0.4 mm P2S nozzle, textured PEI, black and Jade White PLA Basic, 0.20 mm first layer, 0.16 mm subsequent layers, three walls and 15% grid infill. Bambu Studio 02.09.02.65 reloaded both projects with refreshed presets and re-sliced each into 94 layers without plate warnings. The standard P2S AMS retract analysis message and headless preview limitation described below also occurred during these checks.

[Compare the first layers of PLA 03 and PLA 05](../../marshall-mini/versions/v2/views/Marshall-V2-PLA03-vs-05.png). Four nonprinting support blockers in PLA 05 separate the support base into three areas. The support paths leave approximately 2.1 mm or more to the catch footprint on layer one and 3.9 mm above it, excluding the 1.6 mm brim setting. This is an estimate from extrusion widths and paths. The wider unsupported spans may sag. Check that the gaps remain in Preview. After cooling, release each section separately without levering against the arms. Stop if a catch flexes. Check the pocket floor and all four tips before bench fitting.

## PLA 05 in 3D

[Open the offline viewer](../../marshall-mini/versions/v2/views/Marshall-V2-PLA05-viewer.html) in a WebGL 2 browser. Choose **Highlight** to identify the three teal supports and four orange brims. The black tips inside the rings belong to the clips. All of these parts print in black. Drag to rotate or use **Lift supports** to see the separation. The [exploded render](../../marshall-mini/versions/v2/views/Marshall-V2-PLA05-supports.png) leaves the brims on the tips.

These digital views use the snug shell meshes and the support and brim paths from the saved PLA 05 slice. The strand shapes and surface finish are approximate. The separated view illustrates placement. Whether the material releases cleanly still needs a physical test.

## Original V2 geometry and fit

The printed shell replaces the wooden front. Keep the Rituals grid, vent clip and intact refill. The shell measures 90 × 43.16 × 15.04 mm. Its four catches have a 2.68 mm reference height above the rim seat. Actual clearance depends on the grid width. See the [catch section](../../marshall-mini/versions/v2/views/Marshall-V2-snug-preview.png) and [fit notes](../../marshall-mini/versions/v2/Handoff.md).

## Rear access check

The printed front stays in one piece. The original Rituals rear grid is the removable cover. The PLA 03 model has an open 64.21 × 14.90 × 6.08 mm recess with a solid floor. In the central refill area, the embedded toolpath prints temporary supports through layer 63, leaves a gap on layer 64 and starts the permanent floor on layer 65. The supports use the same dark PLA as the housing. Preserve the four catches and pocket floor.

The estimated 61.8 × 12.2 mm raised refill body clears the opening in CAD. The estimated 17.8 mm rim clears the hooks when seated but overlaps their tips during straight insertion. The actual rim dimensions and catch flexibility remain unverified. Stop if the refill or hooks start to bend. Inspect the bed side before deciding whether to change the design.

## Superseded PLA 03 setup

The [PLA 03 project](slicer/marshall-mini-v02-pla-03.3mf) contains one two-colour shell and a prime tower. Assign black or charcoal PLA Basic to filament 1 and Jade White PLA Basic to filament 2. The stored slice uses a Bambu Lab P2S, standard 0.4 mm nozzle, textured PEI, 0.20 mm first layer, 0.16 mm subsequent layers, three walls and 15% grid infill. Keep the stored orientation at 100%. Re-slice if the setup changes.

The [first layer](../../marshall-mini/versions/v2/views/Marshall-V2-back-down-first-layer.png) shows catch tips in black, brims in orange and supports in green. All three print in filament 1. Normal snug supports start on the bed with three top interface layers and a 0.20 mm top gap setting. The [final layer](../../marshall-mini/versions/v2/views/Marshall-V2-grille-up-last-layer.png) shows the inlay and stripe. These diagrams approximate the toolpaths over the shell and omit the prime tower.

Bambu Studio 02.09.02.65 estimates 3 h 24 min 29 s and 57.92 g total, including supports and purging. The slice has 94 layers and 41 filament changes. The project reopened as a manifold model and both meshes matched the rotated V2 originals. The embedded G-code matched the slicer output and checksum. The CLI flagged the stock P2S end-of-print AMS retract command T65535 during analysis. The command matches the original preset and the slice report returned success with no plate warnings. CAD thumbnails replace missing headless previews. The preview metadata uses the tower footprint and first-layer height.

## Assembly with intact hooks

For a bench fit check, place the shell face down with the controls at the top. Seat the sealed refill foil up. Set the grid spring to the left and wider tab to the right, feed the tab through the slot and ease both long edges under the hooks. Stop if the grid bows or the refill is marked. Reattach the original clip to the grid. See the [exploded view](../../marshall-mini/versions/v2/views/Marshall-V2-exploded.png).

## Files

The [archived editable source](https://github.com/garygoh-dev/3d-print-/tree/613549618ca3cef8ba758fd845225e0283b5e634/marshall-mini/versions/v2/source) and [V2 meshes](https://github.com/garygoh-dev/3d-print-/tree/613549618ca3cef8ba758fd845225e0283b5e634/marshall-mini/versions/v2/stl) are from commit `6135496`. The grille-up setup rotates Charcoal1 and Jade together 180° around Y, with the rear catch tips at bed height. The [original three-plate project](https://github.com/garygoh-dev/3d-print-/blob/613549618ca3cef8ba758fd845225e0283b5e634/marshall-mini/versions/v2/print/Marshall-Rituals-P2S.3mf) retains the gauges and both grille-down shells. The [archived design references](https://github.com/garygoh-dev/3d-print-/tree/613549618ca3cef8ba758fd845225e0283b5e634/marshall-mini/versions/wire#design-references) include Avast's Rituals Car. No new licence terms are asserted.

## Print history

2027-01-02 · [First documented print and photos](prints/unknown-date-marshall-mini-01.md). The owner initially reported a closed back. Peeling exposed parallel supports. The owner reported broken clips during gentle cleanup. Print date, exact slicer file and fit remain unconfirmed. PLA is intended for bench testing. Hot-car use has not been validated.

## Decisions

2027-01-02 · Changed the print setup after the catch failure. PLA 04 eliminates supports. PLA 05 uses a 0.24 mm support top gap setting, two interface layers, 0.45 mm interface spacing and separate support sections. Neither setup changes clip strength or dimensions by design.

2027-01-02 · PLA 03 supersedes [PLA 02](slicer/marshall-mini-v02-pla-02.3mf). The owner reported a floating cantilever warning. Refreshing the standard P2S process in Bambu Studio 02.09.02.65 reproduced that warning with PLA 02. The refresh disabled supports and reduced the wall count to two. PLA 03 records the 25 modified process settings in the project’s `different_settings_to_system` list. The same refresh and re-slice retained all 25 settings, generated supports, interfaces and brims, and returned no plate warnings. The original supported toolpath, geometry and thumbnails remain unchanged.

2027-01-02 · The owner approved the snug shell and requested the back against the bed to keep PEI texture off the grille. The grille will show top-layer lines. A 1.5 mm first-layer support clearance gave the slicer room to form a brim around each catch. Top surface speed is set to 40 mm/s.
