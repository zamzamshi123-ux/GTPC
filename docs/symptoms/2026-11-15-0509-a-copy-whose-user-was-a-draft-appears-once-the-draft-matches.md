# A copy whose only user was a draft appears once the draft matches

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.

Family: calls

**Symptom:** an unreferenced inline copy is still in asm, filed as "only drafts use it": its unit's object doesn't emit
it, because the one function that calls the inline is compiled only under `NONMATCHING`. 421120
(`CVehicleModelInfo::IncreaseNumTimesUsed`, used by `CCarCtrl::GenerateOneRandomCar`) and 509870
(`CPad::GetAmountWheelMoved`, used by `CCam::Process_M16_1stPerson`) were both left that way by #2498 and #2533.

**Try:** after a draft is accepted as matching, look for copies again. Compare every function symbol of `build/src/*.obj`
that has no row in `config/matched/` (in any unit) with the bytes of each still-asm stub, with relocated fields masked.
After #2544 and Process_M16_1stPerson matched, the scan found exactly these two, and both matched with no source change
(only `try-func --accept`). The scanner (`bodyall2.py`, run from a worktree after a full build, with the stub list as its argument)
is described in the journal entry of the same time.
