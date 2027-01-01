# Gilbert pocket tool

**Start with [Gilbert 52 R5E](versions/52-r5e/).** This is the latest complete project as of 1 January 2027. It passed the recorded geometry checks and produced two slices. The fit, strength and durability of this revision still need a physical test.

[Open the R5E 3MF](versions/52-r5e/Gilbert-52-R5E-P2S-AMS.3mf) · [Check the tabs first](versions/52-r5c/Gilbert-52-R5C-Tab-Test.3mf) · [Find an older version](versions/README.md)

Gilbert started as a pocket whistle for calling Gilbert back. The 52 mm version combines the whistle, a bottle opener, a can-tab lifter, a short ruler, a handled trolley token, a side pick and one removable printed tape cutter. Two rotating tabs hold the token and pick. A single 6 mm hole takes a pocket cord.

| To answer this question | Read |
| --- | --- |
| Which file should I print and what goes on each plate? | [R5E setup, assembly and checks](versions/52-r5e/README.md) |
| Why did the pin snap? Why did the coin tab spin? | [Print reports and design decisions](DECISIONS.md) |
| Which version changed a particular part? | [Version history and file links](versions/README.md) |
| What happened to the phone stand and refill cutter? | [Concept drawings, options and open questions](concepts/README.md) |
| What should the next print record? | [Test log](TESTS.md) |

## Where things stand

- Keep the 52 × 38 mm footprint. R5E moves the token pocket to leave more material around the cord hole. The opener arm stays solid.
- The frame is charcoal and the inserts are yellow. Both locking tabs share a separate plate so their colour can change independently.
- First check both tabs on the small test blocks. Then test with the actual token and side pick. An empty pivot test missed the original pick problem.
- The printed pick is a fit sample only. Keep it out of your mouth. Both cutter options in the print files are plastic. The phone stand and metal refill ideas are drawings only.

## Keeping the history useful

Keep each existing project with its matching guide, even when a later project has the same filename. Give the next revision its own folder. Record the problem, what changed, the compatible parts and the physical result. Update this page when the starting version changes.

[SHA256SUMS](SHA256SUMS) covers all 28 archived 3MFs. From this folder, run `shasum -a 256 -c SHA256SUMS` on macOS or `sha256sum -c SHA256SUMS` on Linux to check a download.
