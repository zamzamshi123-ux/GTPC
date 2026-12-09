# An accessor whose only instruction clang reuses leaves no inlined record, so the record's absence doesn't rule the call out

Family: calls

**Symptom:** an accessor call matches on PC where Android's text reads the member or calls through another path, and
you're about to reject it because libGTASA's DWARF has no `DW_TAG_inlined_subroutine` for that accessor on the line.
The first case was `CAnimBlendHierarchy::MoveMemory` (4cf800, #3258). `GetAnimSequence(0)->IsFlagSet(ABS_FLAG_DOESNT_OWN_KEYMEM)`
matches. Android's `m_pSequences[0].IsFlagSet(...)` is 57 bytes off: cl hoists the block delta out of the copy loop.
libGTASA inlines IsFlagSet at 338 and has no GetAnimSequence there (its only GetAnimSequence is at 348, in the copy
loop).

**Why:** clang 5 keeps an inlined scope only if at least one instruction is left in it. `GetAnimSequence(0)` is
`&m_pSequences[0]`, and its one instruction is the `m_pSequences` load that line 335's NULL test has already made.
clang reuses that load, so the accessor's scope has no code and no DIE. Compiled by r15c (`line-diff.py --keep`, the
whole unit both ways), the two forms give the same code and the same line table. Their `llvm-dwarfdump --debug-info`
dumps are byte for byte the same once the file paths are masked. The same holds for any accessor whose body is only an
address or a load that's already live: libGTASA's CalcGoToTaskType (66ebe0) has `CPointRoute::GetSize` inlined only
at its first clamp read (2239), and `CPointRoute::Get` nowhere, though Android's text calls both more often.

**Try:** before calling an accessor contradicted by a missing inlined record, compile both forms with r15c and diff
the objects' DWARF (paths masked). If they're identical, libGTASA can't tell the two apart, and the accessor is a
(U) form where cl rejects the plain one. A missing record still rules out an accessor whose body leaves code of its
own, such as a member load nothing else made or a store.

A header change can still block such a form. MoveMemory's needs the invented `KeyFramesInBlock` declaration taken
out of AnimBlendSequence.h. That costs every unit of the precompiled header one symbol, and only shift 0 keeps all
the count-fragile functions (count-windows.py on f1934ded3). Two kinds of payment are free and pay nothing: an
include of a header that's already included, and a forward declaration of a class that's already declared.
