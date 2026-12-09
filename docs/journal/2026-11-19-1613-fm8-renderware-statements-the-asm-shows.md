# 2026-11-19: fm8, three RenderWare FAKEMATCH issues the SDK object's code settles (#821, #2538, #3265)

**Done:** part of a pass over the 17 open FAKEMATCH cleanup issues whose tags are all in src/RenderWare/plugin, world or
src. Three issues lose their last tags, with comments only, so the exes' bytes don't change. Each one is a plain text
that the SDK object's code executes, or the one order of plain statements its code allows. Nothing in the text is
invented, and libGTASA can't tell the forms apart (docs/decompiling.md, "Statements the asm shows"; fm1's #2129, fm6's
#2805).

- **#821** (resmem.c, `~flags & rwRESHEAP_BLOCKUSED`). The original's `mov; not; test dl, 1` is a complement the code
  executes. VC6 makes `!(x & 1)`, `(x & 1) == 0` and the cast forms a `test byte ptr [x], 1` (#1839). zsrv's triage
  compiled Android's three spellings with r15c, and all give libGTASA's code and rows. So Android's `!` is its
  decompiler's choice, as the triage (class A) said.
- **#2538** (`_rxChaseDependencies` 80f0d0, `cluster2->name` in the duplicate error, its last part after #3396). The
  SDK object reads the name with `mov eax, [esi]` (80f3ed), and esi is cluster2, loaded at 80f131. Cluster stays in
  `[esp+20h]`. With `cluster->name`, VC6 reads through cluster's register (724 bytes off), so it doesn't swap a pointer
  for one just compared equal to it. The read the asm executes is cluster2's. clang gives the same code and DWARF for
  both, so Android's choice isn't evidence.
- **#3265** (`TriStripStripTris` 759790, its last two parts after #3389).
  - `bestSize = 0;` and the `currentAttempt` select: the SDK object stores both at the pass top, ahead of the
    `binListArray[0].head` test. So they run on the first bin's path too, where Android's place at the join doesn't run
    them. VC6 adds no store to a path the source lacks it on. libGTASA hoists the select with no row and has bestSize as
    a constant, so Android's place is a guess.
  - The join's `trisUsedTemp = trisUsed; cacheOffset = offset; bestOffset = offset;`: I measured all six orders, and
    only this one matches (the others are 4 to 9 bytes off). libGTASA has trisUsedTemp as a constant with no row.

**Measured, no change** (notes on the issues):
- **#2486** (`CameraBuildPerspClipPlanes`). libGTASA's DWARF puts `target` at 277 in the loop's block with no location,
  and its rows skip 284-286 between the near corner (283) and the far one (287-288). An assignment `target =
  &frustumVerts[i + 4];` at the loop top, after the Sub, after the Add or between the corners, with both planes direct,
  stays at 19 bytes off, and at 32 with both getters. `frustumVerts + 4 + i`, `+ i + 4`, `[4 + i]` and a bracketed
  form also give 19. `target = &frustumVerts[i]` for the near corner is 1158 off. `target += 4` between the corners is
  15 off.
- **#529** (`SkinAtomicConstructor`). libGTASA's rows are 719/720 (declarations), 727:18 (`atomicData =
  RPSKINATOMICGETDATA(atomic);`, an assignment and not an initialiser) and 729:27 (the store). Those forms were already
  measured under VC6 by fmrw and fmE3.
- **#2316** (`MatFXMaterialStreamRead`): one untagged change, and the tag stays. libGTASA's bump arm declares raster,
  nWidth and width at the top of the `if (texture)` body (1099-1101), and its stores come after them (1104/1105). Its
  block's range starts at the first store, and there's no nested block. Our file now has that layout, and it still
  matches. The inliner size doesn't move: with one test bare it still matches, and with four bare it doesn't, as
  before.

**Next:** the skin instance tags (#2854's remap order, #2971) are in a separate PR. The other issues have no new lead
from these sources.
