# 2026-12-04: cops don't hold a one-handed gun like gangsters (GTA_FIXES, from SilentPatch, spF, #5007)

**Done.** SilentPatch's "cops will no longer hold one handed weapons like gangsters; this behavior is now given to
dealers and criminals instead" (SilentPatch for GTA SA, MIT, by Silent, contributed there by iFarbod; used with Silent's
permission), rewritten as plain source under `GTA_FIXES` in `CTaskSimpleUseGun::SetMoveAnim` and
`CTaskSimpleGunControl::ProcessPed` (TaskAttack.cpp).

**Cause, in our source.** Both functions blend `ANIM_STD_GANG_WEAPON_IDLE`, the tilted gangster stance, for a ped
standing with a gun aimed with the arm (a pistol, a micro SMG...) when its type is `PEDTYPE_GANG1` to `PEDTYPE_GANG9`
or `PEDTYPE_COP` (`ProcessPed` asks the cop to stand still with such a gun as well). So the police held their pistols
like gang members, while gang 10, the dealers and the criminals stood up straight. SilentPatch changes the two compares'
bytes (`61E52E`/`61E533` and `625434`/`625439`, the 1.0 US exe's): the range's top from `PEDTYPE_GANG9` (15) to
`PEDTYPE_DEALER` (17), and `PEDTYPE_COP` (6) to `PEDTYPE_CRIMINAL` (20).

**The change.** Under `#if defined(GTA_FIXES)` both tests take `PEDTYPE_GANG1` to `PEDTYPE_DEALER` and
`PEDTYPE_CRIMINAL` (with `ProcessPed`'s other conditions unchanged); the originals are in the `#else`.

**Next.** #5007's list.
