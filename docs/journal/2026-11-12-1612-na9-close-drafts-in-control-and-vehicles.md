# na9: the next closest drafts in Control, Vehicles and Objects

**Measured.** Every unclaimed game draft under Control, Vehicles and Objects, outside na5's four and the claimed files
(zsrv's Vehicle, Automobile, Bike and carctrl, SalihOPP's carai, zyqvolt's script handlers, WaterLevel #287 and
Trailer #281, gangwars #42 and gamelogic #41), with `try-func.py --flags /DNONMATCHING`. The six closest:
`sub_45d060` (5 bytes), `CReplay::IsThisVehicleUsedInRecording` (45de40, 29), `CTrain::DoTrainGenerationAndRemoval`
(6f7900, 76), `CPickups::RenderPickUpText` (455000, 271, its layout differs, so the count saturates),
`CRoadBlocks::CreateRoadBlockBetween2Points` (4619c0, 614) and `CPathFind::GeneratePedCreationCoors` (44e790, 800).
`CPlayerPedData::operator=` (550) was left, as du1 found the compact exe's bytes there are the crack's.

**Done.** No matches. Four drafts got comments with what was tried and two mechanisms are written up; the last two of
the six weren't reached.

- DoTrainGenerationAndRemoval: in a scratch copy of train.cpp, whether a `Magnitude2D` keeps y on the x87 stack is
  decided by how many CVector temporaries the whole function has, in either direction and from anywhere in it, and not
  by symbol numbers (docs/symptoms/2026-11-12-1609). The draft has one more than the original. No code-neutral way of
  dropping one was found.
- IsThisVehicleUsedInRecording: with #2036's allocator log, the packet pointer's range has priority 100 against the
  buffer's 86 and Offset's 72, in every form tried, where the original's registers need it below 72 and Index ahead of
  the switch value (docs/symptoms/2026-11-12-1610).
- sub_45d060 (one load scheduled ahead of another) and RenderPickUpText (cl drops a dead store the original keeps):
  more forms tried, listed in their comments; dead CVector temporaries don't move sub_45d060.

**Tools.** Scratch only: a variant runner over try-func, one over scratch compiles through logging-cl, a K/P counter
for the fsqrt sites and a parser for the `node`/`pick` lines.

**Next.** The train draft: find which temporary in our source the original didn't make. 45de40: a form that gives the
vehicle case's comparison its own range. Then 4619c0 and 44e790, whose ebx/edi swap the allocator log should explain.
