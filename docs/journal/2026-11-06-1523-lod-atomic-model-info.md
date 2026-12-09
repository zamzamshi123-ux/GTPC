# 2026-11-06: CLodAtomicModelInfo::Init

**Done:** `CLodAtomicModelInfo::Init` from `Game/ModelInfo/LodAtomicModelInfo.cpp` (#92), and partial headers for
`CBaseModelInfo`, `CAtomicModelInfo` and `CLodAtomicModelInfo` with the vtable's 16 entries in this build's order.

**Learned:** the other 7 functions are out of reach from this file (see `docs/symptoms/`). `CBaseModelInfo` is 0x20 bytes here,
without Android's 21-byte name, and `cl` puts the `CreateInstance` overloads in the opposite order to Android's.

**Decided:** `CBaseModelInfo`'s members are padding for now, as nothing here reads them. `sub_4C54E0` and `sub_4C5630` don't look
like this class, so they stay.

**Next:** more chunks.
