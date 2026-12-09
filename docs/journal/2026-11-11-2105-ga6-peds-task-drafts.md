# ga6: Peds, Task, Event and Ragdoll drafts with the newest levers

The free drafts in the area (no claim naming them in the last 6 hours, no open pull request, not SalihOPP's
TaskCollisionResponse or zyqvolt's TaskPlayer and Events.cpp) were 16: 5ef710, 5f1fa0, 5f5d80, 612cd0, 618970, 642ae0,
6513a0, 65c1e0, 669420, 66bd40, 6750a0, 682370, 68e950, 690fc0, 691320 and 695090. Each diff was read aligned by
instruction: none had a neg / sbb that the original lacks, and only 695090 (a duplicated tail, not an inline) and
68e950 had another number of calls, so the -2007 clear and the `for`/`while` weights had nothing to act on here.
Most of what's left in these drafts is registers.

- `CTaskSimpleAffectSecondaryBehaviour::ProcessPed` (691320) matches with an else-if chain and one `return bReturn;`,
  plus a redundant `bReturn = false;` (FAKEMATCH #1751, symptom 2026-11-11-2105). It uses Android's
  CPedIntelligence wrappers (GetTaskSecondary, AddTaskSecondary) now.
- `CTaskComplexKillCriminal::ControlSubTask` (68e950) stays a draft, but two of its differences were the source: the
  drive-by's `CruiseSpeed + 10.0f` is a float add (fild / fadd / __ftol2) where Android adds the integer 10, and the
  evacuate event's response is `m_pCriminal->GetWeapon() ? TASK_COMPLEX_KILL_PED_AND_REENTER_CAR :
  TASK_COMPLEX_SMART_FLEE_ENTITY` when the car isn't wrecked, where Android has the re-enter task only (the original
  tests the weapon slot's address with neg / sbb / and 0x77 / add 0x38f). 0x42 bytes short now, from 0x72.
- `CPedAttractorManager::RestoreStuffFromMem` (5ef710) and `IKChainManager_c::LookAt` (618970): loop, test and local
  forms tried, listed in their comments; nothing changed.
- `CPopulation::AddDeadPedInFrontOfCar` (612cd0) is an inline-weight case (the original inlines the two-argument
  `CCamera::IsSphereVisible` here only), but it needs that function made an inline in Camera.h, which zsrv's open
  Camera pull requests touch, so it was left.
