# 2026-11-14: a scan of the cl 13 drafts for commutative operand swaps (tvscan)

**Done.** Every cl 13 game draft's unit compiled with the logging compiler (the build's flags + `/DNONMATCHING /FAsc`,
keeping each unit's `commute` lines), then a register-masked diff against the compact exe looking for differences that
are only a commutative operand swap: two instructions exchanging their operands (`fld A; fmul B` against `fld B; fmul
A`, also `add`/`fadd`), `lea` base and index the other way round, and x87 stack-form hunks (`fmul st(n)` against `fmul
[mem]`) in drafts with at most 60 masked differences. For each one the scan prints that source line's `commute` lines
with every operand's number and the uniform shift of C2 temporaries (`tvN`) or front-end symbols (`$T`, locals,
members) that would reverse the order.

Hits: 6098f0 (`lea`, the only difference), 5ea220 (one swap, the only difference), 557530, 5f5a30, 6c94a0 (8 of 11-16
masked pairs are swaps), 4165b0, 4619c0, 45f380, 60dc50, 6aab50, 5f1fa0, 6d85f0, 430050 (swaps among larger diffs) and
x87-form hunks in 575130, 588050, 6997e0, 6feda0, 723750, 45d760, 554fe0, 5d8590, 6669d0, 7086b0, 4165b0, 4619c0.

| Function | Result |
|---|---|
| `CPlayerPed::ProcessAnimGroups` (6098f0) | Unchanged. The call ranks 803 against the sub's 102 in the major part of the rank, which no count or bracket reaches. |
| `CMenuManager::PrintMap` (575130) | Unchanged. No natural way to 12 fewer C2 temporaries; unused ints in the test's block move the CRect's `$T`s by their count, but at 24 the tvs jump a pool too. |
| `CPlane::PreRender` (6c94a0) | Unchanged in code. 4 unused ints just ahead of the skirt statics turn the forward line's x term (16 bytes); the right line needs +7 mod 8, which breaks the blends, and the hydraulics test is a scheduler tie anyway. |

**Learned.** One formula covers every rank seen: `major.minor`, higher first, a tie keeps the incoming order; the
minor part is 64 times a C2 temporary's number or 32 times a front-end symbol's, times 256 (plus 8) when the operand
is read through it (`[x+0]`), modulo 0x10000. So a dereferenced C2 temporary follows its number mod 4 and a
dereferenced `$T` its number mod 8 (as the earlier symptoms found separately), and a plain pair of symbols can only
be turned by moving one relative to the other. When the majors differ (a call is 8xx, a sum 10x), no count helps.
Unused locals placed between two statements count exactly like ones at the top for the argument temporaries of
inlines (6c94a0), which fits 2026-11-13-1609 (reference temporaries come after every named local).

**Next.** Of the scan's cheap-looking hits, 6aab50's `add [$T2391] [$T2392]` (flips at one symbol either way) is the
only pure count case left, in a 379-pair draft. Helpers: `/home/owner/.cache/gtasa-pc/helpers/tvscan/` (lc.sh
compiles every draft unit keeping the commute lines, scan.py, table.py, lv.py variant runner with SIDE=1 for the
masked diff); the table is `nearmiss/tv-swaps.txt`.
