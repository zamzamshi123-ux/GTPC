# 2026-11-15: form changes after #2620 checked against libGTASA's rows and the DWARF (audit2)

**Done:** the second pass of the #2599 audit. It covers zsrv's merged PRs after #2620 (#2621-#2633) and #2610-#2620,
which #2621's table didn't cover: its header says #2555-#2609. One form isn't the original's, and its tag is back.
One backed form was applied. The verdict table is in `~/.cache/gtasa-pc/nearmiss/audit-tonight.txt` under "Audit 2".

- `CPedAcquaintanceScanner::IsScanPermitted` (603a30): #2629 dropped the head's FAKEMATCH because the DWARF declares
  bIsPermitted at the top. Its LOCATION LIST settles the rest. bIsPermitted is the constant 1 from 4bc468, the IsAlive
  call, before any test, then 0, then 1. Android's `bool bIsPermitted = true;` compiled with r15c gives exactly that.
  Ours (uninitialised, `= true` in each arm) has no location until the tests. So the original sets it true at its
  declaration, which #2629 measured at 161 bytes off on PC. Re-tagged FAKEMATCH (#2515); that issue's body already
  says so.
- `RxLockedPipeUnlock` (805f40): libGTASA's 1838 has columns [21~ 45], exactly `if (0 == pipeline->nodes[i].numOutputs)`.
  Ours gave 40, and Android's `!= 0` gives 40 too. Changed, and it still matches the SDK object. #2630's other
  forms are backed. topSortBlockSize first: line 1761 has one column (32) for both products, because clang puts them
  on the first statement's line, and Android's depChase-first text gives 33. The NULL arm first: the memcpy is six
  lines after the test. `pipeline = PipelineUnlockTopSort(pipeline)` leaves no row, and pipeline's location list
  is identical either way.
- `CInformGroupEventQueue::Add` (4b7cd0): the comment said the line table shows the body nested under
  `if (iFreeSlot != -1)`. It doesn't. Android's early return gives the same rows and columns, and its spacing fits
  slightly better. Comment corrected; the code is unchanged, as the rows are neutral.
- Backed, not just allowed: RotateCam's zero at the X clamp (519810). The DWARF location list starts the constant 0 at
  3cab46, between rows 8172 and 8176, not at the entry. fHitGround (5e2530): 3877's [44 74] is
  `FALL_HURT_MULT_H*CMaths::Max(0.0f, fHitGround - ...)`, a 10-character operand, so the variable and not
  Android's second Magnitude2D() call.

**Method, for the next audit:**

- A local's location list tells an initialiser at its declaration (a constant from the first instruction) from
  stores in later blocks.
- To compare candidate texts, run `line-diff --keep DIR`, then compile the kept spliced file with line-diff's
  `compile_unit` (Android's tools/cc.sh, absolute paths) and run `llvm-dwarfdump --name=<local>` on both objects.
- line-diff breaks on multi-line `/* */` comments in RW files ("ours doesn't compile"). Give it a `--text` copy with
  the block comments blanked; keep the line count.
- line-diff leaks `line-diff.*` folders into TMPDIR, so run it with TMPDIR set to the worktree's build/ldtmp.
