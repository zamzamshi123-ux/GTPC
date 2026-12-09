# 2026-11-16: x3, the three plain drafts SecuROM patched at one instruction (4c4570, 4629e0, 63e990)

**Done:** worked `CAtomicModelInfo::SetupVehicleUpgradeFlags` (4c4570), `CRoadBlocks::GenerateRoadBlocks` (4629e0) and
`CTaskComplexEnterCar::CreateNextSubTask` (63e990) with tonight's levers. None matches. Each draft's comment now says
what was tried and what the original still needs. 63e990's draft text is closer (68 -> 60 bytes); the
other two changes are notes only.

**Learned:**
- 4c4570: the location lists don't help, because libGTASA's prefix tables are static. Every form tried still folds the
  first NULL test: assignments in place of the initialisers, escaped table addresses, dead-block reads of 4 to 40
  table ids, bounded loops and the upgrade test's placement. With the NULL test as a `break` under a bound, the test
  stays at the top of an unrotated loop. The original needs the stored address to reach the rotated loop's entry test
  after branch folding.
- 4629e0: the pre-layout dump (#2792's NOLAYOUT) shows our blocks in source order: the Width arm, the paired search,
  the stubs, the increment, then the chain falling into the script road block. The original's order is what one late
  pass pull would make of this. That needs an unconditional `jmp` to the chain's head ending the block right after the
  Width arm, and only the outer test's two `je`s reach the chain.
- 63e990: 68 -> 60 bytes, and the first difference moved from +0x261 to +0x3aa. The eight FINISHED-only cases now come in
  a new order, with DRIVE_TIMED and SET_PED_IN_AS_PASSENGER sharing one body. That grouping is invented and would be
  tagged on accept, though Steam's layout points at the passenger case. With it, scratch13's round-robin log has the
  !HasAchievedDoor arm's pPed load taking edx, which sends it into the original's stub at 63f89c. Every run of 150
  that fixes this merges DRIVE_TIMED with another case. The only thing left is ALIGN's vtable load (edx where the
  original has eax). The original made one more pick between the door-not-ready FINISHED arm and that load, in code
  it later deleted. The bike path's own CreateNextSubTask_AfterSimpleCarAlign copy gives that pick, but it moves pPed
  out of ebx (2666 bytes). The getters' members are private, so PASS 14's EH member-read exception doesn't apply.

**Next:** 63e990 needs one deleted scratch pick (edx) between the door-not-ready arm and the ALIGN case, with no extra
use of pPed. Look for a duplicate of ALIGN's tail that doesn't pass pPed.
