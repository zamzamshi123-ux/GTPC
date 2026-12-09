# 2026-11-13: TaskAttack.cpp's CTaskSimpleUseGun::ProcessPed (ch7)

**Done** (#254): `CTaskSimpleUseGun::ProcessPed` (62a380, 3,024 bytes) matches and is accepted (FAKEMATCH #2145), and
with it `CWeaponInfo::GetAnimLoopEnd`'s out-of-line copy (608f20, 32 bytes), which only this function emits.

- The draft was Android's text and differed only in block layout (94 lines): the original has the not-blocked path in
  line and the pistol-whip cancel and the blocked-position body after the epilogue. `bPositionBlocked` initialised
  from the right-arm test and cleared for the pistol whip, in place of Android's `false` set to `true`, gives that
  layout, on the first try.
- `GetAnimLoopEnd` comes out of its `#ifdef NONMATCHING` in WeaponInfo.h, as the matching build now calls it. That's
  one more declaration in a shared header, and it flips three pads and nothing else: `CStats::ConstructStatLine`
  (55a780, 3 bytes), `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTask` (5f8180, 9 bytes) and
  `CEventHandler::ComputePotentialPedCollideResponse` (4c2610, 4 bytes). Camera.cpp's `gHCM` pin holds.

**Learned** (docs/symptoms/2026-11-13-0558-*): which of a flag's two outcomes stays in line follows the flag's default,
so a set path's body after the epilogue means the flag started true.

**Decided:** tagged, though the form reads no worse than Android's: nothing but the layout says which was written. The
function is in a pull request of its own because of the header.

**Next:** the three pads, which are the maintainer's.
