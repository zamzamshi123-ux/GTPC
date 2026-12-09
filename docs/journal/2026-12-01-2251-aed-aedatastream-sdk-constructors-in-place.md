# 2026-12-01: AEDataStream's SDK constructors in place: the destructor's libGTASA place and in-class E_NOTIMPL methods (#4475)

**Done:** AEDataStream.obj's two copies out of order, IStream's implicit `ISequentialStream()` (4dc480) and `IStream()`
(4dc5a0), are in place, and with them `Release` (4dc5b0), which came out ahead of `IStream()`.

**Why the copies come out where they do (black boxes, real cl 13):** the implicit constructors of a COM interface chain
(IUnknown <- ISequentialStream <- IStream) are generated members like any other (imp2's G1/G3). Their records follow the
first parsed body that refers to them, the derived constructor's, and the chain comes out one link per round:
`IUnknown()` at the constructor's place in the first pass, `ISequentialStream()` a round later, `IStream()` the round
after, and the constructor last. Within each round, the waiting bodies come out in definition order. So where the two
land among the other functions depends only on what else waits in those rounds.
- `__declspec(novtable)` (objidl.h's `MIDL_INTERFACE`, VS.NET 2002's Platform SDK) changes nothing in that order. Without
  it, only the bases' vtables come out next to their constructors.
- The original's run has the destructor, its vtable's methods and `??_G` in the second round, right after
  `ISequentialStream()`. `Release` (whose `delete this` inlines `??_G`) is in the third, right after `IStream()`. That
  needs the destructor to wait one round. It does when it's defined ahead of `Close`, whose body it inlines.
- The destructor is the first function that stores the vtable, so it anchors the vtable's group: the destructor, the
  vtable, the class's in-class virtual bodies in definition order, then `??_G` (vtx's rule). The original's
  Write..Clone (4dc4d0-4dc540) sit exactly there. Out-of-line definitions would come at their own place in the first
  pass, ahead of `ISequentialStream()`.

**Evidence:**
- libGTASA's DWARF defines the destructor at AEDataStream.cpp:31, right after the constructor (:17) and ahead of
  FillBuffer (:46) and Close (:136). That's backed.
- The eight `E_NOTIMPL` methods in the class are fitted from the original's copy run. Android's CAEDataStream isn't
  an IStream, so it has nothing to say about them. Both are written in comments next to the code.

**Changes:**
- AEDataStream.cpp: the destructor moves to right after the constructor. The eight `E_NOTIMPL` definitions go.
- AEDataStream.h: Write, SetSize, CopyTo, Commit, Revert, LockRegion, UnlockRegion and Clone get their bodies in the
  class.

Measured on main d623bf365 (both runs in the same worktree):

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10 | `matches`, twice (normal exe too) |
| copies out of order (cen6) | 21 in 8 objects | **19** in 7 (AEDataStream 2 -> 0) |
| own functions out of place | 0 | 0 |
| `.text` in place (LINK 7) | 0x42acd5 | 0x42adc6 |
| objects at the original's address | 875/883 | 876/883 |
| LINK 7 image (`--link-only --link7`) | 957 bytes differ (947 `.text`, 10 `.rdata`) | **680** (all `.text`, -277) |
| strict | 20,160 exact, 0 SUSPECT | 20,179 exact, 0 SUSPECT |

Also:
- try-func --all: 0 failed. `--nonmatching` builds.
- check-relocation as main's; data-coverage 0x0 of 0xc3; no non-`.text` symbol moved (12,875); pairreg 2 fixed, 0
  regressed.
- `.bss`: 0 of 1,036 objects differ.
- objcmp: the 10 objects that read AEDataStream.h differ only in cl's numbered `$L`/`$T` labels. With those
  normalised, every function is byte-identical. None of them hosts a count-fragile function.
- cwprobe --full: every room as main's (all -9..+14).
- `count-windows.py --shifts -2:2 --check` passes, with the csv unchanged.
