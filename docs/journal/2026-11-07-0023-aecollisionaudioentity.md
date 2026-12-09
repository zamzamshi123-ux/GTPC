# 2026-11-07: Part of CAECollisionAudioEntity

**Done.** Nine functions match (#115): `Reset`, `UpdateParameters`, `GetSurfaceHardnessVolumeOffset`, `GetCollisionSoundStatus`,
`ChooseCollisionSoundID`, `AddCollisionSoundIDToHistory`, `AddCollisionSoundToList`, `PlayBulletHitCollisionSound` and
`ReportBulletHit`. `UpdateLoopingCollisionSound` (`sub_4da540`), `PlayOneShotCollisionSound` (`sub_4db150`) and
`PlayLoopingCollisionSound` (`sub_4db450`) were tried once from Android's and are far off, in frame and block layout, so they
stay in asm, as do `ReportCollision` (`sub_4dba10`), `ReportObjectDestruction` (`sub_4dab60`) and `ReportWaterSplash`
(`sub_4dae40`), not tried. `sub_4DBE50`, `nullsub_264` and the constructor are left too: the constructor is inline, and the other
two show nothing of this class.

**Learned.** `gCollisionLookup` is at `8ad908`, the same as Android's. The labels of `g_surfaceInfos`' functions say
`CSurfaceData::isAudMetal`, not Android's `SurfaceInfos_c::IsAudioMetal`, and the tool holds a name to its label. Growing
`CVehicle` to reach `m_vehicleType` at 0x594 passed `try-func.py --all` and broke the build by 35 bytes, as `CAutomobile`'s pad
was written for the old size.
