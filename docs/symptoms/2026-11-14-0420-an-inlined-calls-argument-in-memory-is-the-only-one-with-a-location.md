# An inlined call's argument that lives in memory is the only one with a DWARF location: it names v1 or v2

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: tools

**Symptom:** a draft is stuck on an operand order inside an inline whose arguments Android's text may have the wrong way
round, e.g. `DotProduct(n, w)` against `DotProduct(w, n)`, and the line table's columns can't tell, because both
arguments' loads sit in the same header line.

**Try:** list the inline's parameters in libGTASA.so's DWARF (`../gtasa-android/tools/locals.py`, or `llvm-dwarfdump
--name=<mangled> --show-children` for the location itself). clang keeps a location for a `const CVector &` parameter
only while its argument has an address: a local whose members were split into registers gives `[abstract only]`, a
stack local gives `DW_OP_reg0` (the register holding its address). So the parameter that has a location is the
in-memory argument. r15c clang on a scratch copy confirms it: with `DotProduct(w, n)` v1 gets the location, with
`DotProduct(n, w)` v2 does.

- 5ea220 `CPedAttractorManager::IsApproachable`: fDot's inline (line 1772) has v1 at r0 = sp+0x18 = &w, so the original
  is `DotProduct(w, n)`; the other two (1761, 1765) have v2 = vv and vPedPos, so `DotProduct(n, ...)`.
- 557530 `CRope::Update`: DotPr's inline (692) has v1 at r0 = &Diff (sp+276), and Diff's loads are at v1's columns, so
  the original is `DotProduct(Diff, WeightSpeed)`, not #454's written-out sum.

A call's row is at the callee's first column, so a call that sits after a constant in a compare shows the constant was
written first: 5ea220's IsWanderPathClear row is at 1775:57, right after `CPedGeometryAnalyser::WANDER_PATH_CLEAR==`.
