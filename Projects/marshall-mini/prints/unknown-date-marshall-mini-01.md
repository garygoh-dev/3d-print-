---
type: print
date: unknown
result: failed
tags: [print]
---
# Marshall MINI V2 · Rear support removal

## Test

The owner supplied photos on 2027-01-02. The actual print date and file used are unconfirmed. This is the first documented physical attempt for the [Marshall MINI](../marshall-mini.md). Check whether the refill pocket can be cleared with all four catches intact, then check the sealed refill and original rear grid.

## Setup

The [PLA 03 project](../slicer/marshall-mini-v02-pla-03.3mf) is the comparison file. Its P2S slice uses a 0.4 mm nozzle, textured PEI, black and white PLA Basic, 0.20 mm first layer, 0.16 mm subsequent layers, three walls and 15% grid infill. The grille faces up with normal snug supports and brims underneath. Actual machine, filament, temperatures, speeds, cooling and any changes to these settings are unknown.

## Result

- [Before peeling](../photos/unknown-date-marshall-mini-01-before.jpg) shows a continuous dark sheet around four rectangular areas.
- [Partly peeled](../photos/unknown-date-marshall-mini-01-partial.jpg) shows the remaining sheet and parallel fins underneath. Their positions match temporary support paths in layer 6 of PLA 03.
- [After cleanup](../photos/unknown-date-marshall-mini-01-broken-catches.jpg) shows the open pocket and two prominent tabs on one long edge. The owner reported that clips broke despite gentle support removal. The exact point and mechanism of failure are uncertain. Do not mount this shell.
- The PLA 03 support sheet surrounds all four catch positions. Pulling it free could have bent the arms. This is a hypothesis. The photo alone cannot distinguish support contact from a weak layer bond or another cause.
- Actual dimensions, elapsed time, material use and fit are unknown. The target pocket measures 64.21 × 14.90 × 6.08 mm in CAD.

## Next test

Use [PLA 04 without supports](../slicer/marshall-mini-v02-pla-04.3mf) to remove the cleanup load entirely, or [PLA 05 with separate supports](../slicer/marshall-mini-v02-pla-05.3mf) for a grille-up finish. Check for four intact catches before and after cleanup, then test the refill and grid on the bench.
