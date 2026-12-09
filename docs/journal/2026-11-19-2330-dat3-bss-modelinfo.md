# 2026-11-19: dat3, ModelInfo.cpp's `.bss` placed (#2746)

**Done:** ModelInfo.cpp's section (a9b0c8-b4dbdc, 0xb2b14 bytes, with `d2fxModels`) is placed by `data-rows.py bss`, and
five asm files went.
- **`eVehicleType` is in VehicleModelInfo.h**, where Android has it (as `VehicleType`), and Vehicle.h includes
  VehicleModelInfo.h, as Android's does. ModelInfo.cpp no longer includes Vehicle.h, so it has only Camera.h's
  `MIN_HORIZONTAL_ACCEL`, as the original does, and not handlingMgr.h's constants. Game.cpp's stand-in
  `CVehicleModelInfo` went, as the real one now comes in with Vehicle.h.
- **`ms_lastPositionSearched = 0`**, tagged FAKEMATCH (#3382). ModelInfo.h's `GetModelInfo` and `ResetModelInfoSearch`
  touch `ms_modelInfoPtrs` and then it, so under the empty precompiled header it comes first whatever the definition
  order. The original has it after the array (aae948), and a static set to 0 comes after the plain globals.

**The count windows.** The new include puts 586 more symbols ahead of TaskBasic.h in PedGroup.cpp, and 5f8180's
`CTaskComplexSequence` constructor went from 4 to 14 (mod 64; its window is 0-5). A `/FI` sweep kept it at 49-54 more
declarations. What brings it back, all Android's:
- PedGroup.cpp includes ModelIndices.h after EventHandler.h, as Android's does (+169);
- population.h declares Android's `RegenerationPoint_a`, `RegenerationPoint_b`, `RegenerationFront` and
  `bZoneChangeHasHappened` (+8);
- VisibilityPlugins.h declares Android's `ms_defaultRenderer` and `ms_vehicleFadeDist` (+4).

That's 3. Init_overlay.cpp's 5bd830 goes +22 (`"DATA"`), and its window on 3979ff3fe was -25..+23 and +25
(`count-windows.py`). With `ms_bigVehicleLod1Dist` too, it went +24 once cnt's Pad.h change (#3496) was in. The other
fragile units see population.h and VisibilityPlugins.h only where their windows are wide (carctrl, train). Android's four missing VehicleModelInfo.h declarations (`AvoidSameVehicleColour`,
`UpdateVehicleColour`, both `GetEditableMaterialListCB`) cost 14 and move Camera.cpp's functions, so they're left out.

**Learned:**
- **The recurring unread 4 bytes** (Debug, ControllerConfig, garages, gridref, mblur, handlingMgr, watercannon,
  occlusion's c785f0, VisibilityPlugins' c88054, ...) can't be a header static that nothing reads:
  - cl 13 drops an unreferenced `static int x;`, and keeps an unreferenced `static int x = 0;` or `static float x =
    0.0f;`. Either kind goes after the plain globals and before the dynamically initialised constants, which fits.
  - Inside the precompiled header, a static the file doesn't refer to isn't emitted at all, set to 0 or not.
  - One that an inline reads, called with its result unused, is emitted with nothing reading it.
  - So it's a static set to 0, or one read only where the read is dead, in each file or in a header the original had
    outside its precompiled header. No header our sources or Android's have is shared by just those files. dat2's
    placeholders stand.
- **VC6's C1 doesn't order `.bss` by definition or by use.** The same statics in any definition order or use order come
  out the same. For one- and two-letter names the order is that of `4 * c1 + c2`. Names in the same slot come out last
  defined first. Three-letter names land 992 or 993 below `16 * c1 + 4 * c2 + c3`, so it's a hash with a fold not
  found yet. RenderWare's sections also interleave globals the build has as externs or commons
  (baclump.c's `_rpAtomicFreeList` and `_rpClumpFreeList` sit between its statics at c92484 and c924b4). Not placed.

**Gates:** see the pull request.
