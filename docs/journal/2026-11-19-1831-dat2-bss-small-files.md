# 2026-11-19: dat2, `.bss` of fifteen game files in the original's order (#2746)

**Done:** `data-rows.py bss` placed 17 sections in 10 runs, 0x10da0 bytes of `asm/bss` (0x1f3807 to 0x1e2a67), and seven
asm files went. What each file needed:
- **`Camera.h` first**, for `MIN_HORIZONTAL_ACCEL`'s place among the header constants: darkel, record, MonsterTruck,
  QuadBike, door, Bike, Bmx, Heli, Planes.
- **Definitions in the reverse of the original's order:**
  - record.cpp: `NumPlayBackFiles` and `StreamingArray` first;
  - Heli.cpp, Planes.cpp, TxdLoad.cpp, Weapon.cpp and mblur.cpp: their plain globals.
- **Function statics.** Planes.cpp's `bSlidingDoors` and Bmx.cpp's `bMoveWheels` are after their file's header
  constants in the original (c1cafc, c1c83c), each in a section of its own. They're now `OpenDoor`'s and `PreRender`'s
  statics, which is where Android has `bMoveWheels`, as a local. Their alias rows follow the new names.
- **Placeholders** for 4 bytes nothing refers to, named under #3299 as garages.cpp's was:
  - at the end of the plain globals: gridref.cpp's `gridrefUnreferencedWord` (c73c30) and mblur.cpp's
    `mblurUnreferencedWord` (c73c5c);
  - at the start of a section with no plain globals: handlingMgr.cpp's `handlingMgrUnreferencedWord` (c2b9a8) and
    watercannon.cpp's `watercannonUnreferencedWord` (c80720). Each of these sections is 8-aligned, as it has an object
    of 64 bytes or more, and its header constants start 4 bytes in.

**Learned:**
- **The same 4 unread bytes come up again and again.** They're the last of the plain globals, just before the header
  constants:
  - placed already: Debug, ControllerConfig, PedFight, garages;
  - placed here: gridref, mblur, handlingMgr, watercannon;
  - seen but not placed: occlusion.cpp (c785f0) and VisibilityPlugins.cpp (c88054).

  Under the precompiled header, the last plain global is the first one touched. So this looks like one `static` that a
  header in the original's precompiled header defines. It would come in with the files that include that header and
  not with the others (darkel, record, door, ...). Nothing names it yet, so each file gets its own placeholder.
- **protCheck.cpp's 0x80 bytes** (c8cee8-c8cf68) are Android's `g_protCheck_00` ... `g_protCheck_31`. Defined as
  Android has them, they come out right after `triggerDisplay`. The section still isn't the original's, though. Its
  header constants come first, at c8cdcc, in the order `GAME_ACCELERATION_CONST`, `MIN_HORIZONTAL_ACCEL`, ...
  `G_fGravity`, and there are 16 bytes nothing reads at c8cdbc. No definition order or initialiser tried gives that, so
  protCheck.cpp is left as it was.
- **Header inlines block more of the differing files** (the same cause as #3382):
  - Pools.h's getters;
  - stuntjump.h's `GetNumStuntJumps`;
  - shopping.h's three getters;
  - TxdStore.h's and IplStore.h's slot getters;
  - CutsceneMgr.h's five;
  - loadingscreen.h's `IsActive`;
  - Entity.h's `IsInCurrentArea`, which reads `CGame::currArea`. That one is inl's file, and it's all that keeps
    Game.cpp's section (b728e4-b72940) out. Defined as Android has them, with `aDatFile`, `gpCar` and `gpBoat`, the rest
    of Game.cpp's section comes out right.

**Gates:** see the pull request.
