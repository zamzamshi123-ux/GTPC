# 2026-11-13: ch28: the inline audit, the dummy-count sweep, CamControl's start

**Done.**

- **The inline audit** (cam6's ClipBeta mechanism, docs/symptoms/2026-11-13-1511-*), over the whole game: a script
  parsed every function definition in ../gtasa-android/src and in src/Game (qualified name, parameter count, in a
  header or a .cpp, `inline` or an in-class body) and listed the ones whose linkage differs. Each difference in a file
  with drafts or FAKEMATCH tags, and the cheap ones without, was measured with the other linkage on our .cpp
  definition (`inline` added, or taken off), every function of the file through `try-func.py SRC` and each draft
  with `/DNONMATCHING`. The harness was checked first: ClipBeta without its `inline` turns Process_FollowPed_SA back
  into a difference, as cam6 found.

  | Android | ours | functions | measured with Android's linkage |
  | --- | --- | --- | --- |
  | `inline` in the .cpp | plain | TimeCycle.cpp's four Interp helpers, ClothesBuilder's AddBoneWeight, carctrl's three WeaveFor*, font.cpp's GetCharacterSizeFromScript and GetRenderedCharacterWidth, MemoryHeap's AppendFreeBlocks and FillInBlockData, CPad::CPad, pedpath's three list helpers, Renderer's ConstructPtrList and SetupMapEntityVisibility, CShadows::CastShadowEntityXYZ | no change to any function or draft (carctrl's four drafts, font's, Renderer's ScanWorld, Shadows' two) |
  | `inline` in the .cpp | plain | CopyCustomEnvMapPipeMaterialDataDiskToMem, ...MemToDisk | DiskToMem no change; MemToDisk loses its out-of-line copy (5d8c50), so plain is PC's |
  | plain | `inline` in the .cpp | PedAttractor.cpp's nine Compute*/Flush helpers, TaskCar.cpp's AbortIK, GetPedsBopInfo, UpdateBopping | without `inline`: no change (PedAttractor's two drafts, TaskCar's 63e990); ours are inline from the asm (their bodies are in their callers) |
  | plain | `inline` in the .cpp | CVehicle::ReduceVehicleDamage (Vehicle.cpp, Automobile.cpp), CWaterLevel::RenderAndEmptyRenderBuffer | not measured: zsrv's and zyqvolt's files |
  | in-class (header) | plain in our .cpp | Pad.cpp's InputHowLongAgo, SetDebugCamPC, SetInputOccured, SetMapPadOneToPadTwo; Matrix.cpp's operator* and operator+; Vector.cpp's FromMultiply and operator*; CPedStats::GetPedStatInfo; CGenericGameStorage::SaveDataToWorkBuffer; CAutomobile::GetRearHeightAboveRoad | `inline` on our definition drops the out-of-line copy the original has (every call inlines): PC's are plain |
  | in-class (header) | plain in our .cpp | AnimManager, BugstarInterface, hud_colour, VehicleModelInfo, PedType, PC_GrassRenderer, PostEffects, TaskAttack, TaskBasic, TaskCar, TaskCollisionResponse, TaskGoTo, TaskInterior, Vehicle.cpp, boat.cpp (mostly Clone and GetTaskType) | no change to any function or draft |
  | in-class or `inline` (header) | in-class in a .cpp-local copy | Game.cpp, Main.cpp, Init_overlay.cpp, script*.cpp stubs and the like | same linkage (an in-class body is inline), not measured |

  Not measured: overloads the script couldn't tell apart (CColourSet's and CMatrix's constructors, CAutomobile's door
  tests, which have a second definition under NONMATCHING), and the Audio files (zyqvolt's). Moving a body into a
  shared header wasn't tried anywhere, as nothing in the .cpp measurements moved. So the audit found no second
  ClipBeta: where our linkage differs from Android's, either nothing depends on it or the asm shows ours.

- **The dummy-count sweep**: 0 to 8 initialised `float fDummyN = 0.0f;` at the top of each game draft whose notes name
  operand or term order, commute lines, C2's numbering or a count of locals (bytes / sequence-diff hunks / differing
  instructions):

  | draft | 0 | best | notes |
  | --- | --- | --- | --- |
  | CPlane::PreRender (6c94a0) | 1066 (length off by 7) | 4: 16 bytes, same length | the skirt blends and the jump table come right; left: the hydraulics compare's load order and two DotProduct x terms. tiny7 had the same with 8 or 16 ints; Android has no declaration ours lacks |
  | CCarCtrl::PickNextNodeToChaseCar (426ef0) | 1560/47/135 | 2-5: 1547/44/96 | as scr's and ch7's notes (2 to 5 ints) |
  | CCam::Process_M16_1stPerson (5105c0) | 147/9/16 | 4-6: 4/11 (frame changes) | cam5's beta blend count |
  | CCam::Process_AttachedCam (512b10) | 4 | 1 or 5: 2 | as its note (one of the two sums) |
  | CRope::Update (557530) | 58 | 1-8: 54 | |
  | CRadar::DrawBlips (588050) | 8 | 0 | worse with any |
  | IsApproachable (5ea220) | 2 | 0, 1, 6, 7: 2 | |
  | ScanWorld, PrintMap, GetIsLineOfSightClear, ProcessAnimGroups, CreateRoadsignAtomicA, ProcessOneOccluder, AddTrace, CCover::Update, CProjectileInfo::Update | | no count moves them | |
  | CastShadowEntityXY (7086b0), CreateRoadBlockBetween2Points (4619c0) | | worse with any | |

  No count matched a draft, and the counts that move one were already in its notes, so no draft comment changed.
  Skipped: Collision.cpp, Bike.cpp, carai.cpp (claimed), the audio and script files.

- **CamControl (527fa0)**, claimed on #26 with M16 and AttachedCam: 87 hunks of 123 instructions in a sequence diff
  with stack offsets masked, to 84 of 119. The function's start is now the original's: `unk_b6ec34` (PC-only, set by
  the cinema cameras) is a file static, so its store at the top doesn't stop cl reusing `&Cams[ActiveCam]` and
  sinks below the locals' stores as in the original (docs/symptoms/2026-11-07-0756-*); and
  `CCullZones::CamCloseInForPlayer` returns `bool8`, which gives the call's `test al, al; setne al`
  (docs/symptoms/2026-11-10-2306-*). The matched row's symbol changes with the return type (`SAEXZ`), and the
  static gets a `__local_` alias.

**Learned.**

- An Android `inline` on a function whose PC copy matches out of line is often Android's own: where every call
  inlines, `inline` on our definition makes cl drop the copy the original has, which the whole-file try-func shows as
  a missing function. That's a quick way to settle such a difference.
- CamControl's remaining differences are mostly which constants get registers (the original keeps 0x12, 2 and 6;
  ours 2, 6 and 3) and the car garage block. pDoor1 and pDoor2 are never stored before FindDoorsWithGarage in the
  asm, so Android's `= NULL` isn't PC's, but without it every register below moves (119 to 178 differing
  instructions), so it waits for the constants. Android's `PlayerPosition` form of the garage centre grows the frame
  by a CVector (0xc0), and its switches on the vehicle type (0xe4) and the zoom are worse.

**Pins.** `il-dump.py src/Game/Core/Camera.cpp --grep 'gHCM|gHandShaker|TheText|BUSTED'` gives TheText 30,
gHandShaker 46, gHCM 12, BUSTED 25 mod 64 on main and with these changes (the file static and the bool8 move nothing).
cam6's 31/47/13/26 were before later merges. The full build matches.

**Next.** CamControl's constant registers (which uses weigh 0x12 above 3), then pDoor1/pDoor2 unset; M16 and
AttachedCam are where their notes leave them (claims released).
