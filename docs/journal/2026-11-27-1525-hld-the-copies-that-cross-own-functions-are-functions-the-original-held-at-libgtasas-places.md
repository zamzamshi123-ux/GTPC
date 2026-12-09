# 2026-11-27: #3751 (hld) the copies that cross own functions: functions the original held, at libGTASA's places

**Asked (maintainer, 2026-11-27):** the final build comes from the sources and the original tools alone, LINK 7.0
linking cl's objects as they are. Take cpo's "holds that cross own functions" class (108 copies) and the 101 copies
pchc found following functions with code (InitializeUtrax 23, `CAESound(CAESound &)` 16, TaskFlee 9...). Measure
them fresh on main per object, find which copy waits past which own function and why, and land backed source changes
that release the hold without moving own functions, `.bss` or count windows.

**Answer:**
- On main 8a8931c0a, 717 copies are out of order. 375 of them sit on another side of an own function than in
  the original, in 72 objects (`holds.py`, below). Most are stubs (stb's), precompiled copies (pchc's), vtable
  groups in EventHandler (vt1's) or `<std>` rounds (std's).
- **The cause in most of the rest is a function the original held and ours doesn't.** cl 13 writes a unit's first
  round of class-template copies at the end of pass 1, and a function defined ahead of one it calls waits for a later
  pass (ord6, lp1). Where the original has template or implicit copies *ahead* of an own function and ours has them
  after it, the original's function was held. libGTASA's definition order says why each time: it's defined ahead of
  its callee.
- **Landed, definition order only (plus one implicit constructor), same bytes:**

  | object | change | backing |
  |-|-|-|
  | Vehicle | the constructor, the destructor, Shutdown, operator new | libGTASA's Vehicle.cpp:185, 414, 516, 529 |
  | Object | the three constructors first, ahead of operator new and Init | libGTASA's Object.cpp:87 against :265, :340 |
  | setpieces | CSetPieces::Update, CSetPiece::Update, TryToGenerateCopCar, TryToGenerateCopPed | libGTASA's setpieces.cpp:103, 171, 488, 547 |
  | fxEmitter | from CreateInstance on, libGTASA's order; FxEmitter_c's constructor implicit | libGTASA's fxEmitter.cpp:404-2179; the DWARF's FxEmitter_c constructor and destructor are both at the class line (fxEmitter.h:173), so implicit |
  | TexturePool | each pool's Init, Clear, Destroy, Pop and Add as `inline` definitions after the classes, among Find, Resize and GetMemoryUsed in declaration order | PC only: the original's copy order (72fe80-7300a0, 730190-7303b0) |
  | BugstarInterface | SendMsg and CreateBug after the destructor, in the header's declaration order | PC only: the original's copy order (`~CBug` and `??_G` at 509140-509170, ahead of SendMsg) |

  - Copies out of order (cpo's seq2): 717 → **694**. Own functions stay at 18. Copies crossing own functions: 375
    in 72 objects → 351 in 66.
  - `.text` in place: 0x3d8075 (92.22%) → **0x3daabb (92.47%)**. `.rdata` 0x40ea8 → 0x40eb8 (90.23% both).
  - `build.py --link-only --link7`: **389,756 → 378,894 bytes differ** in the compact exe, and 386,249 → 375,387 in
    the patched one.
  - Every object's `.bss` symbols are in the same order (bssdump, 0 of 473 differ).
- AEUserRadioTrackManager's InitializeUtrax (ahead of readSaUtraxDat) and TimeCycle's two `mov eax, ecx; ret` names
  were found here too, but std's #4259 landed the same change first.

## Method (scratch `~/.cache/gtasa-maintainer/hld/`)

- `holds.py SEQ.json [OBJ]`: seq2's items per object; a moved copy "crosses" when the number of own functions ahead of
  it differs between ours and the original. `ctx.py` shows each crossing with its neighbours, `orig.py` the original's
  order.
- `unit.py` (tpl's) compiles one unit with the build's flags into scratch and lists its copies against the reference
  addresses; `probe.sh` does it for an edited copy beside the unit, `ownbytes.py` compares every own function's bytes
  and relocation count between two objects.
- `defcmp.py OURS.cpp Code/...cpp`: our definitions against libGTASA's definition lines (Android's
  `tools/defsites.py`); `mvdef.py` moves definitions.
- Each change: unit.py's copies out of order must drop, no own function may move, own bytes the same; then the whole
  build, seq2, `link7.py --compare`, the LINK image and bssdump.

## Per object: what held what

- **Vehicle.obj**: the original has CPool<CVehicle, CHeli>'s New, Delete and IsValidPtr (6e2a30-6e2b00) ahead of
  ~CVehicle (6e2b40) and the operators new and delete. Ours defined the destructor last, so it was in pass 1, ahead of
  the template round. At libGTASA's place, right after the constructor, it calls functions defined later, so it waits
  and still inlines them as #22 needed: the same bytes. The old comment ("here only so that the destructor below
  inlines it") is rewritten to say both.
- **Object.obj**: the same with CPool<CObject, CCutsceneObject>'s copies (5a1c00-5a1cd0) and the three constructors
  (5a1d10-5a1df0), which call Init: libGTASA defines them first.
- **setpieces.obj**: GetGenerationCoors1, GetGenerationCoors2, GetHelperPoint1 and GetHelperPoint2 (4997a0-499860,
  they wait for CVector2D's precompiled constructor) come after TryToGenerateCopPed in the original. In libGTASA's
  order the two Updates and TryToGenerateCopCar wait for later functions, so TryToGenerateCopPed is the last pass-1
  function and the copies follow it.
- **fxEmitter.obj**: the original has `FxEmitter_c::FxEmitter_c` (4a1920) at CreateInstance's slot, which is the
  implicit-member rule (11-27-0958): the first user's slot, the user waiting. libGTASA has no constructor of its own
  for the class, and ours declared `FxEmitter_c() {}`. With it gone and libGTASA's order, the object is the original's
  exactly: the two scalar deleting destructors and `~FxEmitter_c` among the held functions, FxEmitter_c::Update a pass
  later than CreateParticles. fxEmitter.h's readers are fxEmitter, fxLoad, fxManager, fxSystem and BreakObject, none
  count-fragile (try-func --all 0 failed).
- **TexturePool.obj**: both classes' one-liners come first in the original (72fe10-72fe70), then each class's
  members in declaration order whatever their kind, which is out-of-class definitions with the small ones `inline`.
- **BugstarInterface.obj**: `~CBug` waits for ClearBugBuffer and `??_GCBugstarInterface` for the destructor, so both
  are pass 2. The original has SendMsg after them, so it was held too: defined ahead of SendData, as the header
  declares it.

## What's left of the class

- **Stubs** (script 38+, streaming 38+, Main 16, Frontend 8, hud, tag, phones, TimeCycle): stb's.
- **AESoundManager (18)**: AESoundManager.h is in the precompiled header's closure (weather.h → AEWeatherAudioEntity.h →
  AEAudioEntity.h), so `CAESound(CAESound &)` comes out once the unit's IL has caught up with the header's inlines
  (11-23-0222). A scratch function ahead of it moves it by one copy; three move it by one too. pchc's.
- **AnimBlendNode, AnimManager, Entity, QuadTree**: precompiled copies (Quaternion.h, AnimBlendHierarchy.h, Placeable.h's
  matrix calls, Rect.h). pchc's.
- **EventHandler (33)**: vt1's (#4261).
- **Game (4), AEUserRadioTrackManager's allocators**: `<std>` rounds, std's.
- **MemoryMgr (6)**: GetMemorySize, GetBlockSize and GetBlockId wait in the original, and InternalRealloc,
  RegisterMalloc and RegisterFree with them. They'd wait if they called GetHeapBlockFromMemPtr (declared after them),
  but libGTASA's DWARF declares that one (MemoryHeap.h:131) and never defines it, so they don't. Not found.
- **Pad (7)**: the original has Pad.h's JustDown copies interleaved with Pad.cpp's own functions in declaration order
  (53edc0 between LeftShoulder1Down and LeftShoulder2JustDown). Pad.h isn't precompiled. Not changed: Pad.h is read by
  the count-fragile units.
- **Camera (5)**: `~CHeliCamSettings` (50e080) is a bare `ret`, like `~CIdleCam`, so its name is a choice among
  identical copies; Camera.cpp's window is narrow. Not touched.
- **Collision (4)**: CColBox, CColLine, CStoredCollPoly and CColSphere's constructors are four identical
  `mov eax, ecx; ret` (4119c0, 414d60, 417f00, 417f10). No naming puts all four in order.
- **watercannon (4)**: CWaterCannon's and its audio entity's implicit members come first in the original, at the
  head, but in ours at the end of pass 1. Our file is already in libGTASA's order. Not found.
- **TimeCycle, Bugstar's**: done here or by std.

Gates: see the pull request.
