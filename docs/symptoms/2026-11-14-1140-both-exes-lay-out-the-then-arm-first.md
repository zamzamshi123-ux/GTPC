# Both exes lay out an if's then-arm first

Folded into docs/decompiling.md#dual-matches on 2026-11-15.

Family: flow

**Symptom:** an `if (x == 0) A; else B;` compiles with A first in ours, and both 1.0 (`test al, al; je` to A) and
Steam's VC10 build have B first. `CAEScriptAudioEntity::ProcessMissionAudioEvent` (4eccf0), the mesh gate cases
1100 and 1101: both exes put the 69 (WIRE_FENCE1) call first, Android's text has `m_nMeshGateTriggerCount == 0` with
the 70 call first. Both exes also lay case 1131 out ahead of 1145, where Android's text has it after 1101.

**Try:** swap the arms and invert the test (`!= 0` or the bare member compile the same); move a case block to where
both exes put it. Together: cl 13 433 -> 367 masked instructions, and VC10's layout of those cases becomes Steam's.
When a draft is a SecuROM-rewritten function with a certain Steam pair, VC10's block order against Steam's tells the
source's arm and case order where cl 13's cross-jumping hides it.

**More (steam2, 2026-11-14-1428):** for a big switch, read where each case goes in both exes rather than block by
block: Steam's jump table and 1.0's compare tree give a case -> block address map (`helpers/steamw/dispatch.py` follows
`cmp`/`sub`/`dec`/`jcc`, byte index tables and jump tables for each value; `caseord.py` lists the cases the source has
in another order than each map). In `ProcessMissionAudioEvent` (4eccf0) both maps agreed on five moves (1130 after 1101,
1128 and 1129 after 1189, 1108 before 1109, 1114/1119 before 1028) and on 1166 having a block of its own after 1165
where the source shared 1036's body (`case 1036: case 1154: case 1166:`): written as its own case with a copy of the
body, and with Event passed where four calls had the case's literal, cl 13 went 367 -> 0 and the function matches.
Cases merged in one exe's map but not the other's are tail merges, not order.
