# 2026-11-12: Untried copies, round 9 (nunt10)

**Done:** re-ran round 8's fixed sweep (`sweep7all.py`, `sweep7.py`, `owner.py`, `ulistall.py` without the slot-unit
filter) over every still-asm game slot, against `build/src` and `build/src-nonmatching`, after #1865, #1910 and #1964
landed. The candidate sets were the same as round 8's; what changed is which emitting units are free. Skipped: units open
PR #1890 and #1988 touch, units running agents' worktrees touch, and chunks claimed in the last 6 hours by anyone but
the landed untried rounds. 32 functions match, each placed by its emitter's object order between already-matched anchors:

- ColModel.cpp (5): `CBoundingBox::GetBoundSphere` const / non-const (`40efb0`, `40efc0`), `GetBoundBox` const /
  non-const (`40efd0`, `40efe0`), and `CPools::GetColModelPool` (`40f000`). `CColModel::operator new` now reads the pool
  through `CPools::GetColModelPool()` (same code). With it, the object emits the getter's copy right after General.h's
  `align4bytes`, where the original has it.
- AECollisionAudioEntity.cpp (4): `CAESound::SetEmittedVolume`, `GetAudioEvent`, `SetAudioEvent`, `SetClientVariable`
  (`4d9fb0`, `4d9ff0`, `4da000`, `4da020`). The object's run lines up slot for slot with `4d9fa0`-`4da020`.
- AESoundManager.cpp (9): `GetFrameDelay`, `SetFrameDelay`, `GetRelativePlaybackFrequency`, `GetAudioHardwareAware`,
  `GetPlayTime`, `GetListenerVolume` (`4eef80`-`4ef020`), `CAEPhysicallyPlayingSound::GetSoundReference` /
  `SetSoundReference` (`4ef080`, `4ef090`) and its vector deleting destructor (`4ef480`). Six come from the draft
  `CAESoundManager::Service`, which is now compiled in the matching build (still a draft, its asm still linked).
- Ped.cpp (12): `SetBoundBoxMinZ`/`MaxZ` (`5de730`, `5de740`), `CWeapon::SetWeaponAmmoInClip`/`SetWeaponAmmoTotal`/
  `GetWeaponAmmoTotal` (`5de810`-`5de830`), `CPedIK::SetSlopeAngle`/`SetSlopeRollAngle` (`5de890`, `5de8b0`, each right
  after its getter), `CTimeCycle::GetDirectionalRed/Green/Blue` (`5deae0`-`5deb00`), `CTaskSimpleHoldEntity::GetBoneId`
  (`5deb10`) and `CTaskComplexGoPickUpEntity::GetEntityBeingHeld` (`5deb20`). The setters share bytes, so they are placed
  by elimination: each slot takes the name the object emits next to an already-placed neighbour.
- VehicleModelInfo.cpp (1): `CQuaternion`'s constructor (`4c7390`), just before `GetNumberOfDoors` as in the object.
- audiozones.cpp (1): `CAudioSphere`'s constructor (`508190`), after `SetMaxCoors`.

**Decided:** left:
- PedAttractor.cpp's std:: copies. Its object order names them all: `5e9580` `GetEntity`, `5e98a0` `CPool::GetSize`,
  `5ea080` `_Destroy<CVector>`, `5eadd0` `allocator<CVector>::destroy`, `5eb380`/`5eb450` the tagged `_Destroy_range` for
  `CPedAttractor*`/`CVector`, `5eb810`/`5eb9c0` the untagged ones for `CPed*`/`CVector`, `5ec3b0` `clear<CPedAttractor*>`,
  `5ec3e0` `_Tidy<CVector>`, `5ec820` `~vector<CVector>`. They are left only because another agent (gp3c) claimed a
  PedAttractor draft at 13:19. They are config rows only; take them once that claim is released.
- `40ef90` (`int16 * 1/128` via a .rdata float: a scalar collision-float decompress that Android doesn't have),
  `40f010`/`40f020` (two more `return this` copies after `GetColModelPool`, no name fits), `4eef40`-`4eef70` (CAESound
  float getters at 0x18, 0x48, 0x4c, 0x50 that the original's Service uses and our draft doesn't), `4c73a0`/`4c73b0`.

**Next:** the PedAttractor list above; the 4eef40-4eef70 getters come out once the Service draft reads them as the original
does. Helpers: `/home/owner/.cache/gtasa-pc/helpers/nunt10/`.
