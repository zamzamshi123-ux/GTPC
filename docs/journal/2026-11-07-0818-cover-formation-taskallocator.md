# 2026-11-07: cover.cpp's chunk, with formation and the task allocators

**Done:** #269 covers three of Android's files, so its functions went where Android keeps them: `src/Game/Task/cover.cpp`,
`src/Game/Task/TaskAllocator/formation.cpp` and `src/Game/Task/TaskAllocator/taskallocator.cpp`. 86 of the 88 match. `CCover::Update`
(`6997e0`) is a draft, 6 bytes off, and `sub_69BB30` stays in asm.

**Learned:** Android's source for these was close, and most fixes were small: operands of a comparison the other way round, `MIN`
and `MAX` macros where Android has `CMaths`, and the original keeping `bDoAnyWay` as a static at `c1a554`. PC's cover direction is
`ATan2(...) * (256.0f / TWOPI)`, without the wrap Android's has, and `CanAccomodateAnotherPed` keeps Android's second test the way
round it is, a non-null second ped counting as room. Update reads `floor`, not `floorf`, twice per clamp, and returns at once in
replay playback. `DoLineCheckWithinObject` needs its dot products as z + (x + y) (#907). `CFormation`'s cover points use
`GetBoundSphere().m_vecCentre` for the box offset, which Android leaves uninitialised in `FindCoverPoints`.

**Decided:** `sub_69BB30` is `mov eax, [ecx]; ret` with no references, so there's no evidence which class's getter it is. It stays
in asm, as the rule says. The `TaskAllocatorPool` label became `_ZN6CPools21ms_pTaskAllocatorPoolE`, and `CTaskSimpleLookAbout`'s two
virtuals got second labels, as the checks need the real names ([symptom](../decompiling.md#the-build-the-tools-and-the-toolchain-tools)).
`CTaskSimpleLookAbout` and `CTaskComplexBeInGroup` are declared in `taskallocator.cpp` for now, as `TaskAnims.h` and `TaskBasic.h`
don't have them.

**Next:** Update's vehicle `Magnitude`, which sums y, z, x where the same inline higher up sums x, y, z. `/d2inlT300` gets that part
right and breaks others, so it may be another inline's budget. And why `CPtrListDoubleLink::Add` doesn't inline there: the logging
compiler has no line for it, so the draft writes the node out.
