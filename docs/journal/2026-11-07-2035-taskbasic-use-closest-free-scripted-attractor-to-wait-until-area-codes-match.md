# 2026-11-07: TaskBasic.cpp, CTaskComplexUseClosestFreeScriptedAttractor to CTaskSimpleWaitUntilAreaCodesMatch

**Done:** the fifth part of #239 (`Game/Task/TaskBasic.cpp`), built on #969, #988, #999 and #1012:
`CTaskComplexUseClosestFreeScriptedAttractor`, `CTaskComplexUseMobilePhone`, `CTaskComplexUseGoggles`,
`CTaskComplexInWater`, `CTaskSimpleSetCharDecisionMaker::ProcessPed`, `CTaskComplexUseSequence` and
`CTaskSimpleWaitUntilAreaCodesMatch` (`6346f0`..`6356a0`, clones `636f70`..`6371f0`, virtuals `639510`..`6397c0` and
`639f90`), with the ten `CTaskComplexUseEffectRunning`/`Sprinting` copies (`636780`..`636930`) that part 4 left. 61 of the
64 match, two are drafts and one is left in asm. #1020's `TaskTimer.h` is in, which made part 4's draft
`CTaskComplexSunbathe::ControlSubTask` (`6381a0`) match, so that is accepted here too.

**Learned:** two new files in `docs/symptoms/` (one case's `return new` keeps the others' result in a register; the
compared constant passed on). `sub_634740` is `ComputeClosestFreeScriptedEffect` (its only caller is the class's
`CreateFirstSubTask`, and the body is Android's). PC sets `bUsingMobilePhone` (`0x478`) before `bDontAcceptIKLookAts`
(`0x474`) everywhere, the other way round from Android, and `CEffectUserList::IsUserModel` compares the model index first.
`CTaskSimpleWaitUntilAreaCodesMatch`'s constructor label was decorated with a `CEntity *`; Android's takes a `CPed *`.

**Decided:**
- Drafts: `CTaskSimpleWaitUntilAreaCodesMatch::ProcessPed` (`635640`; the original keeps the two
  `bInVehicle`/`CTaskSimpleStandStill::ProcessPed` tails apart where `cl` merges them) and
  `CTaskComplexUseClosestFreeScriptedAttractor::CreateFirstSubTask` (`639530`; one `push`/`mov ecx` pair the other way
  round in the walk/default block). The latter stays outside `#ifdef NONMATCHING`, as the UseEffectRunning/Sprinting copies
  only come out with it.
- `CTaskComplexInWater::CreateNextSubTask` (`635110`) stays in asm: it needs `CTaskSimpleClimb`'s constructor, and the
  class is declared two different ways in open PRs' `TaskJumpFall.h` (#1005 without a base class, #947 with `TestForClimb`
  only), neither of which `new` can use.
- Labels renamed to Itanium names (the name check failed on them): the `?getId`/`?clone`/`?createNextSubTask`/
  `?createFirsttSubTask`/`?controlSubTask` labels of `CTaskComplexUseClosestFreeScriptedAttractor`, `__clone`/`__getId` of
  `CTaskComplexUseMobilePhone` and `CTaskComplexInWater`, and `?clone`/`?getId`/`?makeAbortable`/`?processPed` of
  `CTaskSimpleWaitUntilAreaCodesMatch` (the last also in `6356c0`'s asm, which calls it).
- Headers: `TaskPlayer.h` copied exactly from #947 (the same in #963 and #1007) for `CTaskSimplePlayerOnFoot` and
  `CTaskSimpleSwim`; `player.h`'s `0x85`/`0x86` in #995's and #959/#1018's words, `Ped.h`'s `0x4f8`..`0x50a` in #995's,
  and `m_PedWeaponAudioEntity` at `0x394` (from `CTaskComplexUseGoggles::CreateNextSubTask`'s `lea ecx, [esi + 394h]`).

**Next:** the rest of the chunk is free: `CTask_86E1DC` (`632b30`) to `CTaskSimpleClearLookAt` (up to `6346f0`), `635110`,
`6356a0` on, the clones `636b40`..`636f70` and from `6371f0`, the virtuals `6389d0`..`639510` and from `6397c0` (except
`6399f0`, `639cb0` and `639f90`), and `5f6710`..`5f6930`.
