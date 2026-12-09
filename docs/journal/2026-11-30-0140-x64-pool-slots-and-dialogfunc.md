# 2026-11-30: the pools' 64-bit slots, and DialogFunc as a DLGPROC (#4421)

**Done:** Pools.h's choice of the task, event and vehicle pools' slots now tests for any 64-bit target (`__aarch64__`,
`_WIN64`, `__LP64__`), not only arm64: on x86-64 it took the 32-bit sizes. The vehicle pool's 64-bit slot is
`char[3136]` under `GTA_PORT` (CPlane's x86-64 size) rather than Android's `CPlane` argument, which needs CPlane's
class in every unit that reads the pool (PC's units include Heli.h). The ped attractor pool gets a 64-bit slot of 256
bytes. Pools.cpp checks the largest classes against the slots with `static_assert`s under `GTA_PORT`. osw.cpp's
DialogFunc returns `INT_PTR`, as `DLGPROC` declares it: x64 rejected `BOOL`, and on Win32 both are `int`.

**Learned:** from clang's x86-64 record layouts: the largest task is CTaskSimpleSlideToCoord (160 bytes, arm64's slot 168),
the largest pool event CEventDamage (80, slot 88), CPlane 3,136 and CHeli 3,128 (so CHeli's slot would be 8 bytes
short), CPedScriptedAttractor and CPedTriggerScriptAttractor 256 (PC's slot is 196). `modern.py --x64` now fails in
one file, rtpng.c, whose `setjmp` needs a modern CRT.

**Next:** class B of #4421's inventory.
