# 2026-11-29: #3751 (wp5) MemoryMgr: CMemoryHeap's three statics defined in the unit, as FAKEMATCH #4351

**Asked (user, through the maintainer, 2026-11-29):** "Accept as FAKEMATCH". That's wp5's measured MemoryMgr form
(#3751 [7248278432](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7248278432)). Open it as its
own PR under a new cleanup issue, with the definitions and the header change tagged.

**Done:** landed as FAKEMATCH under the cleanup issue #4351.
- **src/Game/Animation/MemoryHeap.h:** GetMemorySize, GetBlockSize and GetBlockId are only declared there now. libGTASA's
  DWARF has their bodies in the class (MemoryHeap.h:126-129).
- **src/Game/RwStuff/MemoryMgr.cpp:**
  - the functions go back to libGTASA's definition order (MemoryMgr.cpp:212-887, Android's text), so InternalRealloc
    comes ahead of Malloc and Free, and MallocFromScratchPad ahead of MallocAlignFromScratchPad;
  - RegisterMalloc and RegisterFree go after InitMemoryTracking;
  - the three statics are defined `inline` at the end of the file;
  - only MemoryMgr.obj uses them, and MemoryHeap.obj has no copy of them.
- **Why it works:** InternalRealloc, RegisterMalloc and RegisterFree inline bodies that are defined after them, so they
  wait as the original's do (72f640-72f7c0). The three copies come out after freeAlignPC (72f610-72f630) instead of at
  the head, which keeps every own function at the original's address, Malloc and Free among them. The SecuROM pass's
  refusals in ColModel, pathfind and record that followed those two go away.
- **What's left:** the CStack<int, 16> run (72f5d0-72f600) and the three statics come in the other order, 0x70 bytes.

## Numbers

Rebuilt from main 23dbce8ac (#4350):

| | before (main) | after |
|-|-|-|
| copies out of order (seq2) | 222 | 219 |
| own functions out of place | 9 | 9 |
| LINK 7 image, bytes differing | 87,781 | 85,400 |
| patched image, bytes differing | 84,877 | 83,700 |
| SecuROM refusals | 44 | 40 |

`.text` in place goes 0x4186f4 → 0x418a03. `.bss` is the same and every function's bytes are the same. No count-fragile unit reads MemoryHeap.h
(`count-windows.py --reads Animation/MemoryHeap.h`).

## Next

#4351 closes with a form that libGTASA or Android backs and that holds those three functions, or with the original's
precompiled header if it explains them.
