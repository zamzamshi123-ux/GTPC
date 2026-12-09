# The script switch drafts of script9 to script12

## Done

- `CRunningScript::ProcessCommands1600To1699` (493fe0, #70), `ProcessCommands2100To2199` (470a90, #60) and
  `ProcessCommands2300To2399` (4762d0, #61) match, and so does `CTheScripts::MoveSearchLightBetweenTwoPoints` (493360,
  #70).
- `ProcessCommands2000To2099` (472310, #60) is 2 bytes off, down from 14, and `ProcessCommands1700To1799` (496e00, #70)
  68, down from 79: what's left of both is in their comments.
- `CRunningScript::PlayAnimScriptCommand` (470150) is recorded dual.
- The asm label `EntryExitPool__atIndex` (43ef00) is `_ZN17CEntryExitManager12GetEntryExitEi` now: the name check
  stopped 2100To2199 on it.

## Learned

- Every fix was brackets: Android's `DEGTORAD(x) ((x) * PI / 180.0f)` for the degree conversions, and plain brackets
  round arithmetic elsewhere (`docs/symptoms/2026-11-11-1538-degtorads-brackets-schedule-the-fmul.md`). Splitting the
  statement (`h = x; h *= PI / 180.0f;`) also fixed one of them, but the macro is Android's own form.
- A `CVector(...)` temporary passed straight to `AttachEntityToEntity` gets the original's order in
  ATTACH_CAR_TO_OBJECT but a slot of its own (0x38 against TempVec's 0x5c); DEGTORAD on TempVec's members gets both.
- `build/cs/cases.py` (per-case diff of a switch's try-func `--diff` listing, tagged by the original's jump table),
  `build/cs/vr.py` (try a list of source variants of one switch) and `build/cs/greedy.py` (bracket search, after the
  #1706 agent's) are in the worktree.

## Left

- 1800To1899 (23 bytes), 1700To1799's rest and 2200To2299's frame are stack-slot colouring: brackets in the cases
  involved didn't move them.
- 1900To1999: cl duplicates or cross-jumps other tails than the original's (its comment has the list).
- 2000To2099's ADD_STUNT_JUMP (2068): which of two equal x87 operands cl copies for the end box's first sum.
- RemoveFromResourceManager (470510) and ReadStreamedScriptData (470750): VC10 already gives Steam's bytes; the cl 13
  side differs only where SecuROM rewrote them, which `--equivalent` doesn't accept.
