# Untried functions in quiet chunks, round 3 (nunt3)

**Done:** re-listed the game functions with no row in `config/matched` and the chunks with no claim, release or PR
activity in the six hours before 2026-11-12 04:35 UTC and no open PR touching the unit's source or config files (#1865,
#1890, #1910 and Almamu's #1930 were open). Events.cpp (#36) was re-read with `gh issue view` (100 comments) and was busy.
29 functions match:

- PedIntelligence.cpp's run of copies filed under PedIK.cpp (24): PedIntelligence.h's scanner classes written as Android
  declares them (inline constructors and destructors, `GetTimer()`, classes in Android's order), with
  `SortAndStaggerAllPedsEventScannerTimers` reaching the timers through `GetTimer()`, `~CDecisionSimple() {}` and
  `~CMentalState`/`~CCollisionEventScanner` as Android has them, `~CTickCounter` (already emitted, placed by its
  neighbours), and `CEffectUserList::IsUserModel` (5fe930) with its result in a local like `IsUserType`'s (2DEffect.h;
  its inlined callers in TaskBasic.cpp and PedIntelligence.cpp are unchanged). Symptom 0517.
- AnimBlendAssociation.cpp (2): `CAnimBlendNode::GetSequence` (4ce860) and `CAnimBlendClumpData::GetFrameDataArray`
  (4ce930), the same bytes, each in its class's group (between `SetSequence` and `SetAssociation`; after
  `GetNumberOfBones`).
- AnimManager.cpp (2): the compiler-generated `CIFFRTSKey` and `CIFFRTKey` constructors (4d3eb0, 4d3ec0), where the
  object emits them, just before `RemoveLastAnimFile`.
- entryexits.cpp (1, dual): `CEntryExitManager::GetEntryExit` (43ef00), once `SetEntryExitFlagWithIndex` uses it; its
  only difference is the SecuROM-swapped SIB byte, and VC10 gives Steam's bytes.

**Learned:**
- The PedIntelligence.h declarations flip `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (5f8180, #1602): no
  pad count from 0 to 60 fixes it, 61 does (was 4).
- Explicit vs implicit constructors decide where cl writes their copies (symptom 0517).

**Decided:** left `5feba0` (`xor al, al; ret 4` where Android's header has `CVehicleThreats::IsThreat`: nothing in the
file calls it without writing back the loop the DWARF only hints at), `5fea00`/`5fea20`/`5fec80`/`5feca0` (no Android
member fits by order), `4ce8a0` (`HasBoneTag`: the copy shifts a byte where ours widens to eax, and its inlined users
are matched), `6f2c30` (cargen.cpp's `CCarGenerator::SetRot` without Android's loop: nothing in cargen.cpp calls it,
`Setup` writes `rot` itself), the Pools.cpp `GetNoOfUsedSpaces` copies, and the `mov eax, ecx` slots with several
candidate names.

**Next:** CustomBuildingRenderer.cpp's `SetDNBalanceParam` (5d7e80) and `SetDayNightBalanceParam` (5d7e90), in the
object's order, once #1910 (which touches that unit's config) has landed; clouds.cpp's `GetFluffyCloudsBottomRed/Green/Blue`
and `GetCloudAlpha` (712f10-712f40, b7c502/4/6 and b7c538 are those `m_CurrentColours` members), which only the draft
`RenderBottomFromHeight` emits, once #226 is quiet; the ColAccel.cpp setters when #152 is quiet.
