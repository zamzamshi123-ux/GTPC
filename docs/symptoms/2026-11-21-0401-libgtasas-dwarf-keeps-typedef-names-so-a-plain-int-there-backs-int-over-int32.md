# libGTASA's DWARF keeps typedef names, so a plain `int` there backs `int` over `int32`

Family: data

**Symptom:** a declaration's type spelling that no byte can see: `int32` and `int` are the same type here (`typedef int
int32`), with the same mangled name, so a build matches either way. `CCheat::m_nLastScriptBypasstime` was `int32`
(#3646).

**Try:** read the member's or global's type in libGTASA's DWARF. It names typedefs where the source used them
(`bool8`, `UInt8`, `Bool8`): in the same class `m_bHasPlayerCheated` is `bool8` and `m_aCheatsActive` `bool8[111]`.
So a bare `int` there is the source's `int`, not a typedef of it. aud11 (#3655) changed the member to `int`, which is
Android's text too (cheat.h:13, cheat.cpp:54), same bytes:

```cpp
    // Android's (libGTASA's cheat.h:197, DWARF type `int`, as Android's text spells it); nothing on PC reads it, ...
    static int m_nLastScriptBypasstime;
    static bool8 m_aCheatsActive[92];
```

The member's identity is a separate question: nothing on PC reads its 4 bytes (969190), and Android's `bool
m_bShowMappings` (libGTASA's cheat.h:199) would fit the same place, so the comment says it's undetermined.

**Tree-wide (typ, #3670):** an r15c splice of our text into Android's file for every matched function, with locals
paired to the DWARF's by depth and underlying type and parameters by position, found 176 locals and parameters in 50
files spelt differently from the DWARF with the same underlying type (`int32`/`Int32`/`int`/`RwInt32`/`RwBool`,
`uint32`/`UInt32`/`unsigned int`, `uint8`/`UInt8`/`bool8`, `int16`/`Int16`, `float`/`RwReal`). All 176 took the
DWARF's spelling with the same bytes (whole-file try-func, 0 failed, for every touched file), for example in
CollisionPlugin.cpp's plugin callbacks, whose `offset` and `size` were `int32`:

```cpp
void *ClumpCollisionConstructor(void *pClump, RwInt32 offset, RwInt32 size)
```

Where the DWARF's type has another underlying type the bytes can move:
[11-21-0532](2026-11-21-0532-a-dwarf-locals-type-of-another-underlying-type-must-be-compiled-bool8-for-bool-goes-either-way-and-int32-for-a-16-bit-compare-doesnt-fit.md).
