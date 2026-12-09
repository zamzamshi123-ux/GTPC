# 2026-11-06: CCollisionPlugin

**Done:** all 8 functions of `Game/Collision/CollisionPlugin.cpp` (#18), and `sub_41B180` before them, which is
`CClumpModelInfo::SetCollisionWasStreamedWithModel` (filed under `Collision.cpp`). All matched first time, with no workarounds.

**Learned:**

- Two places where this build differs from Android's source:
  - `PluginAttach` keeps what `RpClumpRegisterPlugin` returns (`_plugin_253F2FA_TK`, at `9689dc`), which Android drops. It's a
    `static int32 unk_9689dc` here, as nothing else uses it and it's next to the file's other static.
  - `ClumpCollisionStreamRead` works out the record's version before the loader switch (`symptoms/`).
- The three stream callbacks are `static`, as on Android, and the asm named them from the IDA database
  (`CCollisionPlugin__read`, `__write`, `__getSize`). Their labels are Android's `_ZL` names now, in their own files and
  `PluginAttach`'s, so the name check could follow `PluginAttach`'s references to them. `functions.csv` keeps the old names,
  as the asm files do.
- `CBaseModelInfo`'s flags are at `0x12` here, and `0x800` is Android's `MI_CLUMP_COLLISION_STREAMED_WITH_MODEL`.
- `--accept` aliased `_RwStreamRead` to an offset from the label before it, as its own label is defined by the script now. It's
  the label the other files have, by hand (`symptoms/`).

**Decided:** `ColModel.h` and `ClumpModelInfo.h` start out with only what this file uses. `CColModel` is a 0x30-byte pad, the
size `new CColModel` asks for, until `ColModel.cpp` (#14) works out its members.

**Next:** `ColModel.cpp` (#14) is the natural follow-on, with `CColModel`'s constructor, `operator new` and
`MakeMultipleAlloc`.
