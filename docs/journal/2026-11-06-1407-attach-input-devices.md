# 2026-11-06: AttachInputDevices

**Done:** #333, `Game/win/event.cpp`: `AttachInputDevices` (`744a20`) matches as written, attaching `rsKEYBOARD` with
`KeyboardHandler` and `rsPAD` with `PadHandler`. Android's version only attaches the pad, so the keyboard call comes from
the asm. Added `src/Game/skeleton/skeleton.h` with Android's `RsInputDeviceType`, `RsEventStatus`, `RsEvent` and
`RsInputDeviceAttach`, and `RwInt32`/`RwBool` typedefs until RenderWare's headers are in `src/`.

**Learned:** `KeyboardHandler`, `PadHandler` and their helpers (`743df0`-`744a1f`) are static in Android's `event.cpp`, but
`config/functions.csv` puts them under `Game/Weapons/WeaponInfo.cpp`. They're declared extern in `event.cpp` for now
(symptoms/2026-11-06-1407-static-callees-still-in-asm.md).

**Next:** move those functions to `Game/win/event.cpp` when that chunk is taken, and make them `static` again.
