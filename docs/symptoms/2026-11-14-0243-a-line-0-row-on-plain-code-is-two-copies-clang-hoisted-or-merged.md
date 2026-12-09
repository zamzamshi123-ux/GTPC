# A line-0 row on plain code in the original's line table is two copies that clang merged

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: tools

**Symptom:** a tag says a statement is written twice (once in each arm of a test, or as two ifs with the same body)
because cl only gets the original's registers or frame when there are two copies, which its cross-jumper then merges into
the one the binary has. The binary can't tell that from one copy: `CTaskComplexKillPedOnFootArmed::ControlSubTask`
(62cce0, #2217, `ChangeFiringTask(FTASK_END)` from two ifs) and `CPointLights::GenerateLightsAffectingObject` (6ffbb0,
#2164, `Distance / Range` in both arms of the anti-light test).

**Try:** look at the instruction's row in libGTASA.so's line table (`tools/lines.py ... --cols` in ../gtasa-android). r15c
clang gives an instruction made by merging two copies from different lines (SimplifyCFG hoisting the same instruction out
of both arms, or sinking two identical tails) line 0, and the row keeps the column of the row before it, so `0:N` says
nothing about N. One copy keeps its own line. Checked with r15c on scratch files: `ChangeFiringTask`'s `this` load (`ldr
r0, [r4]`) is at line 12 with one call after a four-term `||`, and at line 0 with the same call in an `if` and its
`else if`; `vdiv` is at line 14 with `DistScaled = Distance / Range;` ahead of the test, and at line 0 with the division in
both arms.

In the original:
- 62cce0's mobile copy has the call's `this` load (`ldr r0, [r5, #0x8]` at 4e4104) at line 0, the three range tests on
  consecutive lines (TaskAttack.cpp:7396-7398), LineOfSightClearForAttack at 7402 and the inlined call at 7404, so two
  calls split 3+1, as the tag had them. Untagged.
- 6ffbb0's `vdiv.f32 s6, s8, s6` (5b16a8) is at line 0, between the distance test (179) and the type test (181), so the
  division is in both arms. Untagged.

The cut doesn't go both ways: a line-0 instruction can also be a constant a phi needs on an edge (`mov.w r10, #0x1` after
CloseFile in ProcessFileActions, #2113), or a join that a third copy elsewhere reaches (SmartFleePoint's `pReturnTask =
m_pSubTask`, #2237, whose join the vDiff test's else reaches too). Check what jumps to it before reading it as two copies
of the tagged statement.
