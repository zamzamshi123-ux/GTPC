# 2026-11-11: CWaterLevel::RenderWater, CTaskComplexInWater::CreateNextSubTask, and two drafts closer

**Done.**

- WaterLevel.cpp (#287): `CWaterLevel::RenderWater` (6ef650, 2688 bytes) matches, from Android's with PC's differences
  read off the asm: the scroll speed (0.04), the highlight's random range (0.01), the texture address mode (1) and the
  detailed sea bed's distance (600) are variables in `.data` (`unk_8d392c`, `unk_8d3928`, `unk_8d3930`, `unk_8d3934`);
  the second layer's alpha is half the time cycle's water alpha and the main one `256a / (256 - a)`, at most 255; a
  debug flag (`unk_c228dc`) colours each quad by its index; the sea bed's corners set `bBlockTwo = false` again in the
  world, `BlockTwoYMax = 1.0f` at the far edge, and no zero minimums. `CTimeCycle::GetWaterAlpha()` would flip
  `CStreaming::ReadIniFile` (5bccd0) if added to TimeCycle.h, so the member is read directly (FAKEMATCH #1600).
- TaskBasic.cpp (#239): `CTaskComplexInWater::CreateNextSubTask` (635110) matches, with the climb height set to
  `CLIMB_GRAB` and changed in an `if` (Android's ternary stores once, after the compare).
- TaskCarUtils.cpp (#256): `CTaskUtilityLineUpPedWithCar::ProcessPed`'s draft has the bike branch's `fBlendDelta = 0`
  in a last `else`, which gives the original's block layout there. The register swap and the side position's
  `DotProduct` are left; declaration pads ahead of it (1 to 34) change nothing.
- PedGroup.cpp (#56): `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (5f8180) is a draft that compares clean
  with the drafts' header declarations, and its copy of `CTaskComplexSequence::Clone` (5f6710) matches from PedGroup.cpp
  once it does ([symptom](../decompiling.md#registers-locals-and-the-stack-frame-locals)).

**Learned.**

- `x / 16.0f * 255.0f` folds into one multiply by 15.9375; `255.0f * (x / 16.0f)` keeps the original's two, as with
  [a divide then a multiply](../decompiling.md#floats-floats).
- `CTimer::GetTimeStep() * unk_8d392c * m_CurrentFlowX * 0.08f`, written out in each of the four statements, gives the
  original's shared `TimeStep * FlowX * speed` kept on the x87 stack; the factors in the asm's order swap the loads.
- A function in `config/rewritten.csv` as `patched` can still match byte for byte (RenderWater): try `--accept` first.

**Next.** AllocateDefaultTasks' reload order; ProcessPed's registers.
