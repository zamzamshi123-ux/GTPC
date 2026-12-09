# 2026-11-15: bytereg, the byte temporary that takes al out of turn (4d47f0 matches)

**Done:** followed #2588's lead. In 745920 and 4d47f0, a byte temporary takes al right after a `lea eax` for a call's
argument, where the original takes the next register round. `CAnimManager::LoadAnimFile` (4d47f0) now MATCHES, with
the ANP3 flag written as an if/else that calls `SetCompressed(true)` or `SetCompressed(false)`. libGTASA backs this:
the test's columns at line 1112 fit `if(`, and the one inlined SetCompressed left there has call line 1118, the else
arm's. The probe `pAnim->m_bIsCompressed = iFlags & 1` matched as well. The draft's long comment is cut down to what
still explains the source.

**Learned:** see docs/symptoms/2026-11-15-0704-*.
- Scratch temporaries (call arguments' `lea`s, loads of memory operands) get their registers after colouring, round
  eax, ecx and edx in creation order. They aren't in the colour log.
- A byte that is only tested (`test al, al` or `test al, 1`) takes al without taking a turn.
- In a function with exception handling, an inline's `bool` parameter given an argument that reads memory keeps a
  front-end `$T`. A global, an address-taken local or a member all keep one. That `$T` is a coloured range limited to
  eax, ecx, edx and ebx, which takes al in class order and doesn't take a turn.
- An if/else passing constants has no such `$T`. Nor does an `int` or `uint8` parameter, nor a function without EH.
- The `$T` was also why the draft kept pAnim in esi and put `new`'s result elsewhere.
- The register-pick routine (C2 10727e97) breaks ties by class order, with no round-robin pointer. The scratch rotation
  is assigned somewhere between colour_function and the scheduler, and it wasn't located in the time box. Its observed
  behaviour is in ~/.cache/gtasa-pc/ida/bytereg/NOTES.md.

**Not this cause:**
- 745920 Resolutions has no EH. Its original reads the flags as a dword (`mov ecx`, `and ecx, 1`, `test cl, cl`), which
  is a different shape: a byte range whose value is worked out in 32 bits. Still open.
- 63e990 is an EH function, but its first turn has the original one register BEHIND ours, at a virtual call's vtable
  load.
- 60dc50, 6ee5a0 and 4c8e60 have no EH.
- 4dfe30 and 436540 were left to the agents holding them.

**Next:** in other EH functions, look for byte stores through bool setters that take al where the original takes the
next register. Screen with `fs:` in the asm, plus an `and r8, 1` or `setcc` feeding a byte store.
