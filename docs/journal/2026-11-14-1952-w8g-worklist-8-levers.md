# 2026-11-14: w8g, five work-list-8 drafts against their suggested levers

**Done**
- Tried the eighth pass's suggested lever on five drafts, about half an hour each. None moved; each draft's comment
  says what was tried and the counts (rank-drafts masked instructions).
  - 627600 `CTaskSimpleGangDriveBy::LookForTarget` (2): Y3b's tested bool on the side test is 11, as the `||` was.
  - 4e2ee0 `CAEPedAudioEntity::Service` (5): the bike clamp as an inline (CMaths::Clamp, Min/Max either way round, on
    fForwardSpeed or fRatio) is 26 every time. libGTASA's DWARF has no inline there and the row is one column, so the
    clamp is a macro.
  - 6feda0 `CCustomRoadsignMgr::CreateRoadsignAtomicA` (8): `fRsHeight / float(nNumLines)` is libGTASA's text for
    LineHeight. Its two rows are 8 columns apart, and only the functional cast gives that. It's in the draft now and
    changes no bytes. The per-vertex macros for the copies and scales don't move it (8, or 105 through pointers).
  - 72cae0 `CWorldScan::ScanWorld` (4): the outer else and the i == iHighestY arm with their conditions turned round
    are 6-7. Every form with the original's layout reaches the i == iHighestY jmp first.
  - 4d47f0 `CAnimManager::LoadAnimFile` (44): the DWARF has no aggregate for Y6e (iAllocSize and iFlags are int32s).
    Two statement splits and one reorder make no change.
- Skipped 5d8590, as open PR #2498 changes CustomCarEnvMapPipeline.cpp.

**Learned**
- line-diff can tell a conversion's spelling from its columns. For `a / n` with an int n, the divide's row and the
  conversion's are 2 apart (the conversion sits at the operand). `float(n)` makes them 8 apart, `(float)n` 9, and
  brackets leave them at 2.
- In 627600, each fixed-style case's table entry lands on the last copy of its constant in the block layout. FIXED_RHS
  is the only exception, so whatever keeps its copy is specific to the `mov al, 3` copies.

**Next**
- 72cae0: find what keeps the left i == iHighestY jmp's label from being the end label on the jump optimiser's first
  pass. A statement that the optimiser removes only after cross-jumping would do it.
- 4d47f0: the extra scratch turn comes before the ANP3 reads in IL order. A logging compile's temp list for the ANP
  block should show where the original takes one more.
