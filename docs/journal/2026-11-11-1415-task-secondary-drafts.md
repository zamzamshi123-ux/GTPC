# 2026-11-11: TaskSecondary.cpp's drafts worked against the asm

**Done:** twelve of TaskSecondary.cpp's sixteen drafts (#266) match: `CTaskSimplePutDownEntity`'s default constructor
(691990), `CTaskComplexGoPickUpEntity`'s `CreateNextSubTask`, `ControlSubTask` and `CreateFirstSubTask` (691ae0, 691d50,
693610), `CTaskSimpleDuck`'s `MakeAbortable`, `ControlDuckMove`, `SetMoveAnim` and `ProcessPed` (692100, 6923f0, 6939f0,
694390), and `CTaskSimpleHoldEntity`'s `StartAnim`, `DropEntity`, `ChoosePutDownHeight` and `ProcessPed` (692ff0, 6930f0,
693440, 693c40).

**Learned:**

- The floats at 870a64 to 870a90, after the file's header constants, are the file's own named constants (0.1, 0.6, 11/30,
  13/30, -0.2, 0.2, 0.4, 0.6, 8/30, 0.2 and, after `ms_nLengthOfDuck`, 0.6 again), as decompiling.md's data table already
  says for door.cpp's. Declared as file-scope `static const float fConst_<address>`, they're what the constructor, the
  put-down height and both of the pick-up's subtask functions were missing. The names are placeholders.
- The rest was what the asm shows about the source: `== true` dropped where the original has `test al, al`, a result
  local with `break`s, a default then an override where Android has a ternary, `if (TestCollision(false)) b = true;` with
  the flag cleared at its declaration, the rest of `MakeAbortable` in an `else` after the first return, an early return
  in `ControlDuckMove`, positive tests where the original's then-block comes first, equality tests for the box anim
  groups, and a test order taken from the compares (`m_nShotWhizzingCounter > -1` before `pEvent`).
- PC's `ControlSubTask` takes `Abs` of a comparison, not of a difference: docs/symptoms/2026-11-11-1415-*.

**Left:** `DeleteDuckAnimCB` (692550) matches up to its jump tables, which functions.csv splits off as `nullsub_102`
(69259d), so it can't be accepted as one function: a tools/config question. `CTaskSimpleFacial::ProcessPed` (692e80)
keeps another copy of a shared `return true`; `CTaskSimpleAffectSecondaryBehaviour::ProcessPed` (691320) keeps a result
in bl that Android's `bReturn` doesn't give; `CTaskComplexFacial::ControlSubTask` (690fc0) has ebx = 1 where cl picks
ebx = 0. Each draft's comment has what was tried.
