# 2026-11-21: datE, native.c's `Id` and CustomPipelinesCommon.cpp's `.data`; what's left of datB's unnamed bytes (#2746)

**Done:** two of the files datB left because their sections had unnamed values next to the named ones. In both, the
unnamed values turned out to be no new data: one is the linker's alignment and the other is a struct's members.

| file | range | what |
|-|-|-|
| native.c | 8d7384-8d7390 (`.data`) | the SDK's `static RwUInt32 Id = rwID_PCD3D9;`, then 8 bytes of padding |
| CustomPipelinesCommon.cpp | 8d12d8-8d132c (`.data`) | `material`, `surfaceProps`, `whiteColour`, in definition order |

- **native.c:** the SDK's own object (world/pipe/p2/d3d9/native.obj in rpworld.lib, with the game's bytes) has a
  4-byte `.data` that holds only the static `_Id`. The exe's 12 bytes are `Id` (9) and then 8 zeros. Those zeros are the
  linker's padding: the next object, d3d9vertexshaderutils.obj (whose `.data` begins with `D3D9Transform` at 8d7390),
  has its `.data` 16-aligned (`2**4` in the SDK's object). So `Id` is defined `static` again, as in the SDK. The old
  comment said that a C global would clash with the asm's `_Id` label, but the asm is now cut at 8d7390. The rest is in
  asm/data/008d7390_D3D9Transform.asm, which datD released.
- **CustomPipelinesCommon.cpp:** the 14 unnamed labels between `material` and `surfaceProps` are the members of the
  `D3DMATERIAL9`: Diffuse, Ambient, Specular and Emissive, each `{0, 0, 0, 1.0f}`, then a `Power` of 0, 0x44 bytes in
  all. After it come `surfaceProps` `{1.0f, 0, 0}` and `whiteColour` `{255, 255, 255, 255}`, 8d1328, which keeps its
  #3299 marker. The section ends at 8d132c, where PC_GrassRenderer.cpp's placed `CGrassRenderer::m_farDist` begins.
  libGTASA's CustomPipelinesCommon.cpp unit has no variables, so the names stay as they were.

**Left:**
- **Main.cpp** (`.bss` b72c28-b72ca8). The original has these, in order:
  - `version_name[64]` (b72c28), `version_number` (b72c68), `gHorZ` (b72c6c), `g_bUsingAnimViewer` (b72c70);
  - 23 bytes (b72c71-b72c88) that no instruction in the exe refers to, at any of their addresses;
  - the six header constants, then `gColourTop` and `gColourBottom`.

  The four named globals are libGTASA's Main.cpp definitions (lines 293-350) in reverse, as the precompiled header lays
  out plain globals. The next one in that reversal is `RwBool SkipAllMPEGs` (line 293, just before
  `g_bUsingAnimViewer`), which would land at b72c74. That still leaves b72c78-b72c88: 16 bytes with no reader, no name
  in libGTASA or Android, and nothing to show whether they're one object or several. libGTASA's other Main.cpp globals
  (`gameAlreadyInitialised`, `msCollected[40]`, `curMS`, `maxIndex`, `pumpHack`, `skipFrame`) are defined after
  `version_name`, so they would come ahead of it, and the original has nothing there: `version_name` starts the
  section, right after LoadMonitor.cpp's. The section can't be placed without stand-ins for those 16 bytes, so it stays
  in asm.
- **AEVehicleAudioEntity.cpp's two dwords and the EAX SDK's GUIDs** (85eedc-85f03c, `EAX_GUIDS` among them) belong to
  Almamu's dat12 claim, so they weren't touched. deps/dx90bsdk has no eax.h, so it can't name the EAX GUIDs either.
- **protCheck.cpp** (documentation only, re-checking datC's
  [symptom](../symptoms/2026-11-21-0057-protchecks-header-constants-come-out-in-the-originals-order-only-without-the-precompiled-header.md)):
  - **c8cdbc isn't read.** CWeaponInfo::Initialise's reference (5bf7f7, `cmp eax, 0xc8cdbc`) is the end bound of its
    loop over `aWeaponInfo`: WeaponInfo.cpp's placed `.bss` (c8a8a8, 0x2514 bytes) ends there. Nothing in the exe
    refers to c8cdbc-c8cdcc.
  - **The alignment rules out "the constants first" within one section that starts at c8cdcc.** `trapDisplay` sits at
    c8cde8 behind 4 bytes of padding (c8cde4), so it's 8-aligned. A cl 13 `.bss` section that holds a 64-byte or
    larger object is `2**3`: ours for protCheck.cpp is (0x118 bytes, `trapDisplay` at 0). If the constants and the
    arrays shared one section, it would have to start at c8cdc8 or c8cdc0, with 4 or 12 bytes of protCheck.cpp's own
    data ahead of `GAME_ACCELERATION_CONST`. Otherwise the constants and the arrays are in two sections.
  - **Whichever it is, what's ahead of `trapDisplay` isn't just the six constants.** The `.CRT$XCU` run is still
    protCheck.cpp's alone: 8a59d8 holds six entries, 855e40-855ee0, which store c8cdd0, c8cdd4, c8cdd8, c8cdcc,
    c8cde0 and c8cddc, the precompiled-header order. event.cpp, the unit between WeaponInfo.cpp and protCheck.cpp, has
    none.
  - **What that does to datC's conclusion.** Without the precompiled header, the constants' order matches the
    original's, but the order alone doesn't show how the file was built while the 16 bytes at c8cdbc have no owner.
    Android's event.cpp `RwInt32 LastFiveKeyPresses[5]` (20 bytes) doesn't fit them. The plain globals' order,
    `trapDisplay`, `triggerDisplay`, then `g_protCheck_31` to `_00`, is the exact reverse of libGTASA's definitions
    (protCheck.cpp:7-14, 49, 50). That's the precompiled header's layout. Without it, plain globals come in bucket
    order, and 34 names wouldn't land in exact reverse by chance. So the plain run points to a build with the header,
    and only the constants point the other way. Their original order (`GAME_ACCELERATION_CONST` first,
    `GAME_VELOCITY_CONST` before `G_fGravity`) is still unexplained under `/Yu`, and so are the bytes ahead of them.
