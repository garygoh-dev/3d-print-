# Gilbert 52 R5E

[Full two-plate project](Gilbert-52-R5E-P2S-AMS.3mf) · [Small tab test](../52-r5c/Gilbert-52-R5C-Tab-Test.3mf) · [Decision history](../../DECISIONS.md) · [Record a result](../../TESTS.md)

R5E keeps the R5D inserts and tabs. The frame has more material around the cord hole. Moving both tabs to their own plate makes them easy to reprint in a third colour. For a new build, use this complete project. The R5D guide shows the old plate layout.

| Plate 1 · Frame and inserts | Plate 2 · Locking tabs |
| --- | --- |
| ![Charcoal body and four yellow parts](plate-1.png) | ![Long and short tabs with their split pins pointing up](plate-2.png) |
| Filament 1 charcoal for the frame. Filament 2 yellow for the handled token, pick and two alternative cutters. | Filament 3 for both tabs. Orange is a placeholder. The longer tab holds the token. The shorter one holds the side pick. |
| About 6 h 32 min, 22.66 g in the saved slice. | About 15 min, 0.17 g in the saved slice. |

The pictures come from the project. Each plate has its own image scale. Times and weights are slicer estimates.

## Before committing to the full print

1. Use the [R5C tab test](../52-r5c/Gilbert-52-R5C-Tab-Test.3mf) as a first check of the pivot design. The [R5D guide, page 2](../52-r5d/Gilbert-52-R5D-Print-Guide.pdf) shows where each pin goes. The small blocks cannot check clearance over the inserts.
2. Use the planned filament where possible. If the blocks and tabs use the same spool for this test, repeat the check with the actual colours on the full build.
3. Let the bed cool. Flex the plate and lift each part by the flat arm. Press directly over the pin to seat it. Turn each tab ten times. Look for light resistance through the swing and a gentle catch at both ends. A sideways block should hold its tab in place. Stop if a pin bends, whitens, binds or spins through the closed position.

## Bambu Studio

Open the 3MF as a **project**. Download the raw file from GitHub if the browser shows a file page. Use the P2S with a 0.4 mm nozzle, textured PEI plate and PLA Basic. Check the AMS 2 Pro mapping before slicing both plates.

- Keep 100% scale, the supplied orientation, grouping, spacing and **By object** order. The frame and inserts have different heights.
- Saved settings use 0.20 mm on the first layer, 0.08 mm thereafter, 10 wall loops where they fit and 100% infill.
- Keep the painted frame supports. In Preview, look for a continuous gap in each split pin, clear pivot holes and whistle passages, and accessible supports at the side slot and cutter notch. Check print-head clearance if you change the arrangement.

## Fit the parts

1. Clear the removable supports. Keep the small post and the covers over the pick and cutter tips intact. Test both tabs first with the pockets empty.
2. **Token.** Put the ribs up, slide the right edge under the lip, lower the handle and swing the long tab over the left edge.
3. **Side pick.** With the slot facing you and ruler below, put the thin end under the left cover. Place the loop flat over the post with the raised lip facing out. Close the short tab gently. If it turns empty but catches now, check the loop orientation and any support left below it. Keep the printed pick out of your mouth.
4. **Cutter.** Choose the smooth or three-scallop insert. Fit one at a time. Cover the tip first, then press the split ring onto its hub. To remove, lift at the wide notch before sliding it free. Leave it out if the ring lifts or the tip shows.
5. **Cord.** Pass a single end through the 6 mm hole and tie the loop afterwards. Check that it clears both inserts. Use it only for a pocket lanyard.

Run the [loaded checks](../../TESTS.md) before carrying. The opener, cord, whistle and small parts still need physical tests.

## What was checked digitally

The frame mesh measures 52 × 38 × 12.36 mm, including the ruler. This is the frame alone. The seven pieces form seven closed meshes. The 6 mm bore and local material around it were checked against the model. See the [measurements](../../DECISIONS.md#cord-hole-and-frame-size).

Bambu Studio 02.09.02.65 returned success for both plates with empty per-plate warning fields. Its command-line log also reported missing preset directories, a colour warning and an invalid `T65535` command. That command matched the installed P2S end sequence. The project contains three filament assignments. Confirm your local presets and colours, slice again and inspect Preview. The archive contains project files. Slice locally to generate G-code.
