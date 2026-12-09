# "is at both A and B" only says something when both addresses are data holding the literal's bytes

Folded into docs/decompiling.md#constants-and-data on 2026-11-14.

Family: tools

**Symptom:** `try-func.py` prints `data at N of .rdata is at both A and B` (or `goes to A, which isn't data`) dozens of
times above a draft's byte count. Over the 259 drafts, 125 print at least one `is at both` line, 2290 lines in all, and 16 an `other kind` line.

**Try:** discard the ones that are only the draft's code being out of step with the original's. The comparison pairs
references by their place in the function, so once the lengths differ an "address" is four bytes of some other
instruction (`is at both 859a3c and dd82424`), and a `.bss` line pairs two zeroes. What's left when both addresses are
in a data section, the operand sizes agree and both hold the literal's bytes was three drafts: `CVehicle::AddSingleWheelParticles`
(the 871d94 of 2026-11-13-0932), `CBulletTraces::AddTrace` (723750: 858b50 and 859ef8, a float zero and a double one,
see 2026-11-13-1009-a-compare-with-a-double-zero) and `CBrightLights::Render` (7241c0, the `other kind` line of
2026-11-13-1009-a-literal-where-the-original-reads-a-writable-float). A check that doesn't depend on the code being in
step finds the rest: disassemble the original function, take every absolute address an x87 instruction reads, and for
each `__real@` literal the draft's object refers to list the addresses read that hold its bytes at its size. A literal
found at an address that isn't the one the game's other files alias it to (`config/aliases`), with no named constant
of the file aliased there, is a constant of the file: `sub_5f1fa0` (ComputeEntityBoundingBoxCornersUncached) reads
6.0f from 86c6a8, the next float after `ms_fTargetRange`, `ms_fInAirOffset` and `ms_fClearTargetSearchDistance`
(86c69c to 86c6a4), and `CAutomobile::PreRender` (6aab50) reads its `m_nSuspensionHydraulics * 0.0002f` from 871010,
which the file already has as `DOZER_COL_ANGLEMULT`. A double whose low half is a float's bytes (872508's 0.99975 for
-2.0f, 85a310's 1.0 for 0.0f) is the false hit to drop, by the operand's size.
