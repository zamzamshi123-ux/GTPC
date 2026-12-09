# bd1: function boundaries that keep drafts from being accepted

**Fixed:** `CPhysical::ApplySpringDampeningOld` (544100). config/functions.csv had it as 544100 (0x44) and sub_544144
(0x13c). The first row ends on `push ecx` and runs on into the second, and nothing calls 544144. The draft, compiled with
`/DNONMATCHING`, gives all 0x180 bytes once the rows are one (`try-func.py ... --flags /DNONMATCHING`: `matches`). Now it's
one 0x180 row, with the two asm files concatenated and config/link.txt one line shorter. The build matches before and after.
The draft's config/matched row now gives the new size. The draft wasn't accepted: zsrv's n5a claimed it on #6 at 02:26.
#6 has a comment saying that it matches now.

**Audit:** looked at every draft and every game or RenderWare row still in asm, five ways:

- each draft's size in its `--nonmatching` object against its row. 81 drafts are longer than their rows. Masking
  relocations, none has more than half its extra bytes the same as the original. None has a tail that lines up with the
  end of a later row better than with its own row's end. Only jump tables line up, and those are all relocations.
- drafts much shorter than their rows (124). Each one's tail either lines up with its own row's end or matches nothing
  (far-off drafts such as Pad.cpp's ResetAverageWeapon, a single function with a jump table).
- asm rows that end without a `ret` or `jmp`. All of them are in config/rewritten.csv, where the crack left junk after
  the `ret`, or in Libraries, or end in a jump table (Radar's DisplayThisBlip).
- jumps and calls into the middle of a neighbouring row. The only calls are `_rpSkinIntelx86MatrixBlend`'s own
  subroutines (#1770). The jumps come from jump tables decoded as code, from rewritten functions or from real tail calls.
- rows starting with a `jmp` into the next row: only 7f1920, which #1770 fixed. Function sizes from the RW36 SDK's
  d3d9 release libs, against the RenderWare rows: the only differences are matched functions or Game/RwStuff's
  d3d9raster.c, which is the game's own version and not the SDK's.

Nothing else had clear evidence, so nothing else changed. Game/Unknown's 402370-4036c1 rows and sub_49CAAF are
unaligned and partly unreferenced, but they're the protection's code or the crack's (CStuntJumpManager::Init is
`moved`). The rwcseg routines (857000-857432) are hand-written asm with no draft.
