# 2026-11-30: #3751 (fpc, split by the maintainer) CTaskAllocator() defined after its class

**Asked (user, ruling on #4456):** split #4456: land the taskallocator half, which adds no symbol; the Camera half
(`~CVehicleCamTweak`, FAKEMATCH #4442) narrowed count windows (Stats 55a780 and PedGroup 5f8180 lost all room upward)
and goes back on #4475's list.

**Done:** `CTaskAllocator()` moves out of its class, after it, still inline in taskallocator.h (FAKEMATCH #4441,
standing approval (1)). taskallocator.obj's copy then comes after `~CTaskAllocator` and `ProcessGroup` (69bb60), as in
the original's run. Only taskallocator.obj copies it.

## Measured (fpc, #4456, on main 4ee4a4d7e)

- seq2 copies out of order: one fewer (taskallocator.obj 1 -> 0), no new ones.
- The definition adds no symbol: PedGroup.cpp, the one count-fragile unit reading taskallocator.h, keeps its window;
  every other window is unchanged.
- `.bss`: unchanged.

## Next

The Camera copy (`~CVehicleCamTweak`) needs a form that costs no symbol in Camera.h's readers, or a backed (else
invented) declaration paying it back in Stats.cpp and PedGroup.cpp (#4475).
