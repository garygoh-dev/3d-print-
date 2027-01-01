# Why Gilbert 52 looks this way

[Current build](versions/52-r5e/) · [All versions](versions/README.md) · [Print reports](TESTS.md) · [Concepts](concepts/README.md)

This records the design discussion through 1 January 2027. The choices below describe the intended design. Model dimensions and physical observations are labelled separately.

## Pocket size and functions

- Gilbert is a dog recall whistle that also carries small tools. Preserve the whistle passages, bottle hook and can-tab lifter. Keep the edges smooth and all tips covered in a pocket. Sound and opener life still need testing.
- [Gilbert 01](versions/01-original/Gilbert-Guide.pdf) was 85 × 36 × 13.2 mm assembled. The sliding caliper and long ruler cost space and the jaw could slide off. The 52 mm direction dropped the caliper, shortened the ruler and whistle layout, and used the faces and narrow edge for storage. Avoid projecting arms on the everyday version.
- Use a compact raised ruler in the frame colour. The printed name and paw on the back looked poor, so R5 removed both. Keep the paw on the token. The ruler keeps 41 ticks even though the final “40” label gave way to the cord opening.
- The trolley token is sized around the Singapore $1 use case. Keep the round working end, no decorative octagon, a ribbed handle for extraction and a pocket with a solid floor. The round spare in early projects was dropped. The wide version gave the handle a 9 mm grip. Check trolley compatibility in practice.
- The removable printed cutter sits on the back. The pick uses the thickness edge, leaving the broad faces available. Widen the finger recess where the user needs to lift a part. Keep material under the pivots.

## Two different failures, two different fixes

### Short tab and yellow pick

**Reported on the early print.** The short charcoal tab slid in with no click and turned freely while empty. Once the yellow loop was on the post, the tab would barely pass over it. Forcing it two or three times separated the head from its own pin. The pin fell out in one piece when the frame was tipped over. The larger token tab initially felt fine.

The moving pin and the fixed post inside the yellow loop are different parts. The failure was at the moving pin. The empty test points to interference over the loaded loop. The exact fracture cause remains unproven.

- [R2](versions/52-r2/) was a separate replacement STL. [R3](versions/52-r3/Gilbert-52-Side-Clip-R3-Guide.pdf) strengthened the pin root and rounded the end of the split. A separate project let the original frame stay in use. The 3MF also preserved the orientation and settings when the STL was hard to save.
- [R4](versions/52-r4/Gilbert-52-Pick-R4-Fit.png) corrected the **yellow loop**. The old inward lip could lift the loop by 1.30 mm. Put the flat side against the slot and the raised lip out towards the finger recess. The model then leaves 0.60 mm under the tab. Check the seat for support debris before changing the socket.
- The printed pick is for mechanical fit only. Earlier versions tried storage for a separate 45 × 3 × 3 mm pick, then a printed loop, then the wide side recess.

### Long tab and trolley token

**Reported after the R3 replacement.** The larger replacement pin felt snug on insertion but the tab turned straight past closed with the token installed. It had no click or stop. A snug push-in fit alone did not hold the tab in position.

[The R4 trials](versions/52-r4/) separated two possible fixes. The trial frame reduced only the token pivot from 3.52 to 3.46 mm for a check with the R3 tab. The R4 long tab restored the bump from 0.28 to 0.34 mm and moved the shoulder 0.06 mm closer to the arm for a check in the original frame. The R5 combination used both changes. There is no recorded pass for either isolated trial.

### What should hold each tab now

From [R5C](versions/52-r5c/Gilbert-52-R5C-Print-Guide.pdf), two small ridges provide turning resistance. A bump seats in a recess at each end of the swing. The shoulder limits lift. Resistance should come from the pivot and the catches, leaving the inserts free of scraping.

| Model target | Long token tab | Short side tab |
| --- | ---: | ---: |
| Socket diameter | 3.46 mm | 3.52 mm |
| Width across ridges | 3.50 mm | 3.56 mm |
| Free lift before shoulder catches | 0.13 mm | 0.14 mm |
| Bump height | 0.34 mm | 0.32 mm |
| Closest gap above insert during rotation | 0.28 mm | 0.60 mm |

The nominal squeeze is just 0.02 mm per side. Printed tolerances can swamp that. Test the [small blocks](versions/52-r5c/Gilbert-52-R5C-Tab-Test.3mf) and the loaded frame before judging either fit. If only one tab fails, change that side separately.

## Printed cutter and finger access

The first cutter was so recessed that it was hard to lift. [R4](versions/52-r4/Gilbert-52-Cutter-Grip-R4.png) thickened the split ring from 1.80 mm to a peak of about 3.25 mm and added a fingernail lip. The thickest point sits roughly 0.16 mm above the frame in the R5 assembly. [R5](versions/52-r5/Gilbert-52-R5-Print-Guide.pdf) opened the side of the frame to give a 14 mm entry for a wider fingertip.

The smooth and three-scallop printed cutters share one recess. Install one, cover the tip and check that the ring stays down. Neither has a recorded durability advantage. The [refill cutter](concepts/README.md) is a separate study.

## Cord hole and frame size

| Revision | Why it changed |
| --- | --- |
| R5 | The 3.34 mm hole was too small for the intended cord. |
| [R5B](versions/52-r5b/) | A 9 × 4.8 mm slot and separate gauge explored a folded 4 mm cord. The slot cut into the bottle opener arm. |
| [R5C](versions/52-r5c/) | Moving the slot to the last ruler tick restored the solid opener arm. Its section at the old slot increased from 55 to 113 mm² in the model. The pick recess kept its width and became 1.19 mm shallower at the back. The slanted opening looked out of line. |
| [R5D](versions/52-r5d/) | One straight 6 mm round hole lets one cord end pass through before tying a loop. No second passage is needed. Only about 1.04 mm of material remained locally. |
| [R5E](versions/52-r5e/) | Keep the same footprint and single bore. Move the token pocket and pivot group inwards 1.05 mm, ease the edge bevels, adjust the hole position and put material back behind the pick recess. The opener stays solid. |

**R5E model check.** The shortest measured distances from the cord opening were 1.704 mm to the outer surface, 1.717 mm to the pick recess and 1.726 mm to the token pocket. These are local distances. The token-to-opener gap is about 1.10 mm. One area above the whistle is still about 0.86 mm. The cord is for a pocket lanyard only. No load rating has been established.

**Why keep 52 mm?** Uniform scaling changes the token diameter, pivots and working gaps. The R5 section showed just 1.65 mm between the pin socket and cutter pocket. A flush ruler could save about 0.22 mm of assembled thickness, but would change the raised ruler. Moving the pocket was first discussed as a route to 51 mm. R5E used the space for the cord wall instead. A shorter or thinner version needs the same deflection, twist and retention checks as its baseline.

## Print choices

Charcoal frame and yellow inserts make the loose parts easy to spot. A single AMS plate was convenient on earlier versions. R5E gives the two tabs their own plate for independent colour and cheap replacements. The third colour can match the frame. Both tabs print flat, pins up.

Some replacement parts broke during removal. A repeat was better. PLA Matte was suspected, but the tests did not isolate filament, print settings or removal force. Use PLA Basic as the comparison material. Let the bed cool and flex it. Do not pull on a pin. Thick walls and solid infill alone cannot fix a bad seat or guarantee layer strength.
