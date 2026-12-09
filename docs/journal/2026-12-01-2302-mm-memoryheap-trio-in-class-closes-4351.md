# 2026-12-01: CMemoryHeap's GetMemorySize/GetBlockSize/GetBlockId back in the class (#4475, closes #4351)

**Done:** MemoryMgr.obj's last three copies out of order (CStack<int, 16>'s constructor, push and pop, 72f5d0-72f600)
are in place, and FAKEMATCH #4351 goes. The three CMemoryHeap statics are back in the class, as libGTASA's DWARF has
them (MemoryHeap.h:126-129). Their bodies read the block through `GetHeapBlockFromMemPtr(pMem)`, the in-class helper
the DWARF defines right after them (:131). The out-of-class definitions at the end of MemoryMgr.cpp are gone.

**Evidence for the bodies (libGTASA's line table, Android's `tools/lines.py --cols`):**
- GetBlockId's inlined code (in RegisterMalloc and RegisterFree) is at MemoryHeap.h:129 column 53 on armv7 and column
  83 on arm64. The two are 30 apart, which is the length of `GetHeapBlockFromMemPtr(pMem)->`. Column 53 is the helper
  call, where armv7 puts the load once the helper's address arithmetic is folded into it; column 83 is `refId`. The
  cast form `((HeapBlockDesc *)pMem - 1)->refId` is 29 characters to the member, and its `-` would be 6 before it.
- GetBlockSize's code is at :128 columns 92 (`blockSize`) and 102 (the `+`) on both, which fits the same form.
- The helpers GetHeapBlockFromMemPtr and GetHeapFreeBlockFromMemPtr have no inlined-subroutine record and no line row
  anywhere in libGTASA. Yet PC's MemoryHeap.obj writes copies of all four helpers (72e730-72e760, in the DWARF's
  :131-:134 order), so its functions call them. libGTASA's GetDebugInfo (MemoryHeap.cpp:728) reads
  `pDesc->m_debugInfo` (columns 9 to 16), and the line that sets `pDesc` from the helper has no row. So "the DWARF
  shows no call", which is why #4351 and `rw3` set this lead aside, was never evidence against it.
- GetMemorySize has no use in libGTASA. It's written the same way, since its copy's place needs the same wait.

**Why it places them (real cl 13 black boxes, a MemoryMgr-shaped unit):**
- An in-class body that inlines a LATER in-class body waits a pass (hld5's F; in-class bodies are keyed in the
  class's text order). Held bodies are written after the pass-1 tail, in key order. So the three come after the
  template instances and ahead of InternalRealloc, RegisterMalloc and RegisterFree, which wait because they inline
  them. That is the original's run.
- The same three with the casts written out don't wait (they come at the head). Neither do they with the helper
  defined before them, with a static data member, or out of class right after the class. Out of class at the unit's
  end (#4351's form), they come in pass 1 at late keys, ahead of the instances: #4351's residue.
- Referring to a template member also holds them, but writes that member's copy.
- Template instances are always the pass-1 tail (tpl's TI1). That's the same with the members in or out of the class,
  the template defined early or late, or the template in the precompiled header. An explicit instantiation writes
  every member, uncalled ones too.

**Cost:** GetHeapBlockFromMemPtr's copy is now in MemoryMgr.obj too. LINK keeps MemoryHeap.obj's (72e730), which
comes first. Only MemoryHeap.cpp and MemoryMgr.cpp read MemoryHeap.h.

Measured on main d623bf365, both runs in the same worktree (`.wt/mm`):

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10 | `matches`, twice (normal exe too) |
| copies out of order (cen6) | 21 in 8 objects | **18** in 7 (MemoryMgr 3 -> 0) |
| own functions out of place | 0 | 0 |
| adjacent original pairs (pairreg) | | fixed 1, regressed 0 |
| `.text` in place (LINK 7) | 0x42acd5 | 0x42ad18 |
| objects at the original's address | 875/883 | 876/883 |
| LINK 7 image (`--link-only --link7`) | 957 bytes differ | **879** (-78) |
| strict | 20,160 exact, 0 SUSPECT | 20,166 exact, 0 SUSPECT |

Also:
- try-func --all: 0 failed. `--nonmatching` builds. check-relocation and data-coverage (0x0 of 0xc3) are as main's.
- newsyms: 12,875 non-.text symbols, none new, lost or moved.
- objcmp: section changes only in MemoryMgr.obj (its order, and GetHeapBlockFromMemPtr's copy added). fncmp: all 47 of its functions keep their bytes and relocations, and all 35 of MemoryHeap.obj's.
- The LINK 7 map has GetHeapBlockFromMemPtr at 72e730 from MemoryHeap.obj.
- `.bss`: 0 of 1,036 objects differ (bssdump).
- cwprobe --full: joint rooms identical to main's.
- count-windows --check passes; config/count-windows.csv unchanged.

**Next:** #4475's census is 18 copies in 7 objects. CStack<int, 16>'s copies needed no change of their own: template
instances always come at the end of cl 13's first pass, so the fix was making the three statics wait, as the
original's did.
