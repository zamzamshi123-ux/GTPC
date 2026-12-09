# vtstubs: the remaining asm-only game stubs

The plan was to name the ~90 bare stubs left by #2498 by the vtable slots that point at them. That doesn't work, because
none of them has a reference. Re-checked against main at 982d0f226, 148 of the 177 functions in
nearmiss/asm-only-game.txt are still unplaced. Leaving out the static initialisers and EH handlers leaves 127, and a raw
byte scan of the compact exe finds no absolute pointer or rel32 call to 123 of them. The only real references are
421120, 5eccb0, 6e52d0 and 7467d0. The linker didn't fold identical functions (each vtable's empty virtual has its own
copy), so these copies are not vtable entries. Symptom 2026-11-14-2306 has the numbers.

## Placed (3)

- 44cf80 `??0CPathFind@@QAE@XZ`: pathfind.obj already emits it in that slot (align.py UNIQUE). No source change.
- 509a10 `??1CIdleCam@@QAE@XZ`: Camera.obj already emits the copy. No source change.
- 509a20 `CheckValidCam()`: Android's empty function, which libGTASA defines right after `CIdleCam gIdleCam;` and before
  `CCam::Process`. Ours is defined right after our `gIdleCam`, below the count-fragile functions. All of Camera.cpp still
  matches (518500 included), and so does try-func --all.

## Tried and dropped

- 4c5930 = `CModelInfo::PrintModelInfoStoreUsage()` by libGTASA's order: it is empty at ModelInfo.cpp:157, between
  Initialise and ReInit2dEffects, both of which PC defers. So it lands right before GetModelInfo, where the stub is. Its
  declaration in ModelInfo.h (+1 symbol) breaks a function in each of Camera.cpp, PedGroup.cpp and Init_overlay.cpp.
  Reverted, and it stays in asm.

## Looked at, no identity

- Camera's 16 nullsubs: eleven sit between WaveFunc and IsTargetInWater and five between DoAverageOnVector and
  ShouldPedControlsBeRelative. Of those five, three are `ret 10h` and one of them is Android's empty
  `Process_BehindCar` (libGTASA line 19368), but nothing says which. Camera.h declares five more body-less `ret 10h`
  candidates (Process_Circle/Debug/ModelView/TopDown/TopDownPed), and there are eleven `ret 10h` stubs. Order alone can't
  match them up.
- Android's other empty out-of-line functions in the stubs' files (helper tinyand.py) have no free slot in PC's order:
  CPad::ProcessPCSpecificStuff and DebugFreeAim, CPlayerPed::RotatePlayerToTrackTarget, BitfieldError, and
  CMemoryMgr::Init/Shutdown, which are already matched on PC.

Helpers are in the worktree's build/vts/: refs.py (label refs), rawrefs.py (byte scan of the exe), icf.py (vtable-target
bodies), neigh.py (matched neighbours), cu.sh (libGTASA functions of one .cpp by line), and tinyand.py.
