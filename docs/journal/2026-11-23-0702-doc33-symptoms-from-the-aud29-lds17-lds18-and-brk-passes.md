# 2026-11-23: symptoms from the aud29, lds17, lds18 and brk passes (doc33)

**Done:** I wrote up the rules from aud29 (an audit with no PR), lds17 #3899, lds18 #3904 and brk #3907 that no
symptoms file had yet. I re-read each row I cite from libGTASA (`tools/lines.py --cols` in ../gtasa-android) and
read the unreferenced-type DIEs from cst's `unref.jsonl`. The landed lines are cited as they are on main 633808be6,
with #3907 merged.

New files:

- order: [11-23-0656, an implicit conversion sits where the converted expression starts](../symptoms/2026-11-23-0656-an-implicit-conversion-sits-where-the-converted-expression-starts-so-conversions-and-widening-loads-are-column-anchors-besides-the-operators.md).
  This is aud29's rule. The examples are UpdateRespectStat Stats.cpp:2187 (the int-to-float at :21, where
  `10 * ...` starts), GeneratePanesForWindow glass.cpp:713, and BreakableStreamWrite BreakObject.cpp:279, whose
  widening `ldrh` sits at `pInfo`'s column. BuildStatLine 1534 is the caveat. The file also gives lds18's reason the
  operator-order test landed none of opo's 152 rows.
- order: [11-23-0659, a bracket libGTASA's columns can see is evidence](../symptoms/2026-11-23-0659-a-bracket-libgtasas-columns-can-see-is-evidence-not-class-ub-cl-13-ignored-it-at-twelve-sites-and-every-placement-must-be-tried.md).
  It covers lds17's StoreRealTimeShadow tag (rows 1336/1337), brk's twelve same-byte sites, the `&&` column, and the
  placement ambiguity (ProcessSphereSphere 1056). It links the 2026-11-20 class UB ruling for brackets no column can
  see.

Extended rather than duplicated:

- 11-20-1049 (assignment inside a condition): lds18's GetBoundingBox (the local declared at the top, row 298, gap 48)
  and ProcessPed (3666:6 to :49, the extra bracket's one column). It also gives where ait's six reverse leads ended
  up.
- 11-23-0230 (cast DIEs): lds18's ShotInfo 284 (a constant +13 shift after `(CPlayerPed*)`, DIE 0x0127cc4d), script11's
  `CTask *pTask` with a cast at each `AddTask` (DIE 0x00611366), and the `CTaskComplexSequence *` DIEs that a template
  instance's cast leaves.
- 11-23-0524 (operand swaps): the birds pigeon rows 1030/1031, where the operator's column is the row's only column,
  and a link to the new conversion file.
- 11-21-1436 (preludes): lds17's per-job shims. These are push/pop round a redefined macro, Android members of the
  same shape, PC statics and a PC inline in the prelude, and rewrite rows for a return type and a PC-only conversion.

**Learned:** brk's PR says that r15c puts "the second test's compare and branch" at the `&&` column. In the rows I
read, the instructions there are the first test's: PlayGunSounds 980:21 (`cmp r0, r8` / `beq.w`), GenerateCarCreationCoors2
385:48 (`cmp r0, #0x4`), ProcessOpenDoor 11358:42 and ShotInfo 284:29. The later tests sit there too when they
have no column of their own. The bracket arithmetic, +1 inside and +2 at the `&&`, holds either way, so the file
words the rule from the instructions. ProcessSphereSphere's row 1056 puts the second test's code at an inner column
(:23) instead, so the `&&` rule says nothing about where the second test goes.

**Decided:** lds17's DEGTORAD/RADTODEG markers and sprite2d's body aren't written up again. 11-23-0047 already says
that libGTASA's columns, not the folded spelling, decide. aud29's dod3, cst2 and lds16 confirmations found nothing
wrong, so they stay in its result file. I kept lds17's shim note as part of 11-21-1436, not a file of its own, as
its patterns are that file's.

**Next:** extend lds18's `altck.py` with the conversion and load columns and with `vmla` handling, then re-run it on
opo's 108 rows that keep the operator order. brk's 22 ambiguous-placement leads need a second source, such as a sister
row or the DWARF.
