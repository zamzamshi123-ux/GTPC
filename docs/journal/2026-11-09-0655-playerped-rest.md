# 2026-11-09: PlayerPed.cpp's leftovers (#243)

**Done:** after #838 and #927, FindTargetPriority (the old draft), KeepAreaAroundPlayerClear, ProcessWeaponSwitch,
Compute3rdPersonMouseTarget, FindNextWeaponLockOnTarget and DrawTriangleForMouseRecruitPed match, and so do two of the
file's used inlines, `CTaskSimpleUseGun::GetIsReloading` (sub_609340) and `CTaskComplexSmartFleeEntity::GetFleeEntity`
(sub_609370). ProcessAnimGroups (one byte) and FindWeaponLockOnTarget (125 bytes) are drafts.

**Learned:** PC's versions of these differ from Android's in places that matter: the camera-mode lists and slot loops of
ProcessWeaponSwitch, the spray-can tag search and the two angle cones of FindWeaponLockOnTarget, `CCamera::m_bUseMouse3rdPerson`
where Android asks CHID, and `CanIKReachThisTarget(..., true)` in the lock-on finders. Symptoms filed for an uninitialised
local sharing a parameter's register, results arrays larger than their count, 2D distances as two float locals, and the
switch-with-assignments form.

**Decided:** `CDarkel::FrenzyOnGoing` is redeclared as `bool` in PlayerPed.cpp as hud.cpp does, as darkel.h's is int32 for
its draft. `CPlaceable::GetRight` gets the #1078 file-local inline for DrawTriangleForMouseRecruitPed.

**Next:** SetRealMoveAnim (0xaa0) and ProcessControl (0xe20) weren't tried; sub_609360 (`return m_pAnim` at 0x2c) is
probably `CTaskSimpleUseGun`'s inline `GetAnim()`, which ProcessControl would emit. The other stubs (sub_6096F0, sub_609700,
sub_609DD0, the two nullsubs, sub_60F8B0) have no callers and no evidence of a class.
