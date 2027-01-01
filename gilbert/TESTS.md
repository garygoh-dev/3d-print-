# Gilbert print log

[Design decisions](DECISIONS.md) · [R5E checks](versions/52-r5e/README.md) · [Version history](versions/README.md)

## Reported on physical prints

| Part | Observation | What the next test needs to separate |
| --- | --- | --- |
| Original side tab | Slid in without a click. Free when empty, almost blocked over the yellow loop. Head snapped off after two or three forced turns. The intact pin fell out when the body was tipped. | Pin retention, pin-root strength and clearance over the seated loop. Check all three. |
| Replacement side tab | Some broke before coming off the bed. A repeat was better and the tab was accepted for the next iteration. | No controlled comparison of PLA Matte and PLA Basic. The saved Matte project does not identify which print failed. |
| Long token tab | The first one felt sturdy. The later R3 replacement fitted snugly but spun past closed with the token in place. | Whether the bump seats, whether the shoulder allows too much lift and whether each pivot gives steady resistance. |
| Cutter and back | The cutter was hard to reach. The back branding printed poorly. | Try the raised grip with the side notch. Check for snags and tip exposure. Branding was removed. |
| Cord | The small hole did not take the intended cord. | Check the actual cord against the single 6 mm through-hole. The R5B folded-cord gauge tests an older shape. |

These observations came from the design discussion. The precise early wide-recess save used for the failed print was never identified. There is no recorded physical result for the complete R5E build.

## Next physical checks

- [ ] Record the exact revision, material per plate and any Bambu Studio overrides. Run the [two pivot blocks](versions/52-r5c/Gilbert-52-R5C-Tab-Test.3mf) first.
- [ ] Turn each tab ten times on its block and then on the frame, first empty and then loaded. Record the two end catches and turning resistance separately. Stop for binding, whitening, bending or free spin.
- [ ] Over a tray, remove and refit each insert 20 times. Close the tabs and shake gently ten times. Repeat with the other cutter. Reject movement, a lifting ring or an exposed tip.
- [ ] Check the cord at both faces for abrasion and cracks. Confirm the cord clears the inserts. Inspect the opener arm after light use. Stop for slip, flex, whitening or cracking.
- [ ] Test the whistle gently away from ears and pets. Check the vent and inlet if it hisses. Keep the printed pick out of your mouth.
- [ ] If testing a smaller frame, compare flex and twist with identical supports, loading, orientation, material and print settings. Recheck all fits.

## Add a result

Copy this block for each physical test. Keep failed attempts too.

```text
Date and project path
Printer, nozzle, plate and settings changed
Frame, insert and tab filaments
Tab seating and removal from bed
Long tab, empty and loaded, cycles and catches
Short tab, empty and loaded, cycles and catches
Cutter type, finger access and retention
Cord diameter, fit and damage
Whistle, openers and trolley fit
Outcome and one change to try next
```
