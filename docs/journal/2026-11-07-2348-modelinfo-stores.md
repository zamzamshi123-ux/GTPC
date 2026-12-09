# 2026-11-07: CModelInfo's Add*Model functions and the time model infos

**Done:** 23 of what was left of `Game/ModelInfo/ModelInfo.cpp` (#2), from Android's source:
- The nine `Add*Model` functions.
- `CTimeModelInfo`'s and `CLodTimeModelInfo`'s constructors, `GetModelType`, `GetTimeInfo` and both destructors.
- The time stores' constructors and destructors (`ModelTobjData__constructor`, `CLodTimeModelInfo_init`,
  `ZN6CStoreI14CTimeModelInfoLi169EED2Ev`, `ZN6CStoreI17CLodTimeModelInfoLi1EED2Ev`).

No FAKEMATCHes.

**Learned:**

- Android's nine stores, defined `static` in the file under its names, compile to the original's code. Their labels are IDA's
  (`atomicModels`, `pedModels`, ...), and the name check doesn't stop a `static` on them. Defining them gives the
  dynamic initialisers the build now sets aside, and the time models' inline constructors, vtables and destructors come
  out with them.
- The stores' strides are this binary's sizes: 0x20 for an atomic, 0x24 for the damage, LOD, time and clump model infos,
  0x28 for the LOD time and weapon ones, 0x44 for a ped and 0x308 for a vehicle. `WeaponModelInfo.h` is Android's class,
  which is 0x28 here.
- `CStore` has Android's constructor and `GetNextItem` now, and `CTimeInfo` its constructor (`m_otherModel = -1`).

**Next:** the other stores' constructors and destructors, and `Initialise` and `ShutDown`.
