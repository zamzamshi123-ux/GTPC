# A change that removes an inline's last use in a file drops its out-of-line copy, even where that use was inlined

Family: calls

**Symptom:** a narrow change toward libGTASA's rows (an accessor replaced by what it does, as Android's text has it)
leaves the function's own bytes as they were, but `try-func.py` reports another recorded function "isn't in" the
file, or the full build loses a copy other files call.

- `CEntryExitManager::SetEntryExitFlagWithIndex` (43ef90): libGTASA's row 473 reads the pool with no entryexits.h
  rows (Android: `mp_poolEntryExits->GetSlot(index)`). With `GetSlot` there, `GetEntryExit`'s out-of-line copy (43ef00,
  called from script11.cpp) is no longer emitted in entryexits.cpp (ld3).
- `CColStore::Shutdown` (4114d0): `NUM_COL_SLOTS` for `GetSize()` drops `CColStore::GetSize`'s copy (ld3).
- `CCarEnterExit::SetAnimOffsetForEnterOrExitVehicle` (64f860): libGTASA's form, `GetAnimSequence(0)`
  for each of our five `GetAnimSequences()`, keeps the function's bytes, but `try-func.py` then says
  `CAnimBlendHierarchy::GetAnimSequences` isn't in the file. Its copy (4d1350) is in TaskCarUtils.cpp's range of the
  exe, so PC's text used `GetAnimSequences` there, whatever libGTASA inlines, and dwt2 (#3522) left it.

**Try:** keep the use (#3424 kept `GetEntryExit(index)`, the file's only one, with a comment saying why). cl 13 emits
an inline member's out-of-line COMDAT in a unit that uses it even where it inlines that use, and that copy can be the
one the exe keeps for other files' calls. So the copy counts as a byte change of the narrow edit. The out-of-line case
(a copy kept only by a caller that went under `#ifdef`) is decompiling.md's `RemoveScript` row.
