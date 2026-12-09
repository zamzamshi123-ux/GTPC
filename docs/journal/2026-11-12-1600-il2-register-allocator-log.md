# 2026-11-12: il2, logging cl 13's register allocator

Task: continue il1 (#2023): find the graph-colouring allocator in `C2.DLL` and log its decisions, try it on a "registers
swapped" draft, and VC6's `C2.DLL` if time allowed.

**Done**
- Found it from `color.c`'s cold asserts back to their hot code: the driver `1072311b` loops over the seven register
  classes (6 down to 0, from the lists at `1086fd54`); `1072550c` puts each class's live ranges (hashed by id at `1086e3c4`)
  on a list sorted by `+0Ch` priority, highest first, ties to the lower `+44h` (`107270f9`); each one taken off either stays
  in memory (`+40h` weight not positive, `1072a5b1`), goes back in the list, spills (no free register, `107ad61d`), or is
  given one by `10727e97`: scores at `1086e28c` start at 0, its preferences (`+38h`, copies with fixed registers) subtract,
  ranges with one register left add 100 times their weight, and it takes the lowest in the class's order (`10853194`,
  class 0 `eax ecx edx esi edi ebx ebp`), writing the register symbol (`10865dac + 60h * reg`) to `+10h`. `107289af` then
  takes it out of the neighbours' free sets (`+20h`).
- Probed `+0Ch`'s updates (`107258b9`, `107258d8`, `10725e00`): per block, weight times references (two for a read and a
  write), less the block's weight where the range is live without one. In a simple loop the loop's blocks weigh 8 and the
  others 1 to 4.
- `tools/patch-c2.py` logs it, with the rest, behind `/d2Fg`: `colour`, `node`, `pick`, `memory`, `none`, `later` lines
  (docs/decompiling.md#the-register-allocator), names as the listing gives them. Objects with logging on were the same as
  stock cl's but for the two timestamps (the header's and the `comment:` text) for TaskAttack, RwCam, cover, Camera, Stats,
  Ped, Automobile, streaming, EventHandler, pathfind, PedGroup and train, built with `/DNONMATCHING`. `none` never came up in
  them or in a test made to run out of registers, so that hook hasn't run.

**Validation: `GetTexturePoolsMemoryUsed` (730660, RwCam.cpp)**: the original keeps the count in ebx and total in edi, the
draft the other way round. The log: pPool 51 takes esi, then `i` at 31 takes edi before `total` at 23. `i` has two references
in the entry block (the load and the test, weight 3: 12) and one before the loop (the index, +4); total has one there (6)
and is live through the pre-loop block unreferenced (-2). For the original's registers total has to come off first. Forms
where the loop counter is a temporary of C2's (`for (i = n; i != 0;) { i--; ... }`, `while (i--)`, a for counting down) give
the counter 19 to 21 and total 22 to 25, so total does get edi and the counter ebx, but the count is loaded into eax and
copied (`mov ebx, eax`), as the draft's comment says. `if (gNumTexturePools != 0)` round the do-while leaves `i` at 27 and
total at 25; pPool computed from the global there drops `i` to 21 and gives total edi and `i` ebx, but puts the count in
esi with pPool. No natural form tried gives one range for the count below total, so it stays a draft.

**Coordinator's question: `CCover::Update` (6997e0, #269)**, 25 against 26 `int zzN = 0;` probes: the integer allocation is
the same (every `node` and `pick` line but for the listing's numbers), and so are the constant temporaries' lines. The
only code that differs is the vehicle loop's Magnitude, the x87 sum's term order. What changes at 26 is that every C2
temporary's number goes up by 32 (`tv1079` at 0 to 25 probes, `tv1111` at 26 to 57, `tv1143` at 58): C2 seems to start
its own numbers past the front end's, in steps of 32. So whatever orders the sum is keyed on those numbers, not on the
allocator or the mod-64 table, and it isn't in this log.

**Not done**
- VC6's `C2.DLL` (RenderWare): not looked at.
- The x87 code and the sum's term order: where C2 orders a commutative sum's operands wasn't looked for.
- `CTaskSimpleFightingControl::MakeAbortable` (61dd00) was logged too: pEvent 51 esi, pPed 12 edi, iPriority -3 ebx, this -5
  ebp (its only free one), where the original's order must be pEvent, this, pPed, iPriority, so `this` needs over 12.
  Android's text gives the same numbers.
