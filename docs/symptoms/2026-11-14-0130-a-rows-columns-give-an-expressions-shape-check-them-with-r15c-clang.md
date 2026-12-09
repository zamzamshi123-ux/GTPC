# A line-table row's columns give an expression's shape: compile candidates with r15c clang to read them

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: tools

**Symptom:** a tag says only one spelling of an expression matches, where Android's differs: operands in another order
(`CHeli::TestSniperCollision` 6c6890, #1793, matched only with GetRandomTrueFalse in a bool local), a copy passed instead
of a built vector (`CPedGeometryAnalyser::IsWanderPathClear` 5f2f70, #1095), or a sign folded into a quotient
(`CGeneral::GetATanOfXY` 53cc70, #470).

**Try:** `tools/lines.py libGTASA.so <mangled> --cols` in ../gtasa-android, then compile candidate lines with the
original's compiler, `../gtasa-android/build/clang-r15c-build/bin/clang++ --target=armv7a-linux-androideabi -mthumb -O2
-g -c t.cpp`, using the same indentation (tabs, one column each), and compare the columns with `llvm-dwarfdump
--debug-line`. clang gives a call the column where its callee starts, an argument's copy the column where the argument
starts, an implicit or C-style conversion the column of its operand, and an arithmetic instruction the column of its
operator or of its first operand. Read that way:
- 6c6890's line 1656 has the add at 37, the bool's conversion at 39 and the multiply at 69, so the constant comes first:
  `ZRotSpeed = -0.05f + CGeneral::GetRandomTrueFalse() * 0.1f;` matches with no local.
- 5f2f70's ends load at 1553:26 and 1554:22, the `x` of `CVector startPos(vStart.x` and `CVector endPos(vEnd.x`. The
  call's two copies are at 1573:36 and :54, with the call at :6. A scratch
  `if(!CWorld::GetIsLineOfSightClear(CVector(startPos),CVector(endPos), ...` gives exactly 6/36/54, and Android's
  `= vStart` gives 21/19. So the tagged form is the original's.
- 53cc70 has each divide on a line of its own (139, 144, 152, ...) and each ATan on the next line, with Value its only
  local. `Value = -X / Y; Value = 0.5f * PI + CMaths::ATan(Value);` in every arm, with Android's signs, matches.

A missing row proves nothing: clang folds stores into selects and drops no-op statements without leaving a row.
