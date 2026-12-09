# A declaration scanner row is home in Android's header, then the SDK module's, then the definer's, so a PC-only name in its definer's own header stays

Family: tools

**Symptom:** xpr's scanner (`~/.cache/gtasa-pc/fm/xpr/scan.py`) lists file-scope declarations that sit in a different
file from the one that defines them, as candidates for #4061. After #4098 it still had 61 rows on main: 20 in
`.c`/`.cpp` files and 41 in headers. Most of the header rows are not copies, and moving them would put a declaration
somewhere the evidence doesn't.

**Try:** decide each row's home in this order (dcl3, #4099), and move only the ones that aren't home yet:

1. **Android's own header**, where Android's text declares the name, checked with `git -C ../gtasa-android log -L` so
   that it is Android's own commit, not a PC-forms wave. That covers RpAnimBlend.h's
   RpAnimBlendClumpUpdateAnimations, AESmoothFadeThread.h, ModelToVoice.h's gGlobalSpeechContextNextPlayTime,
   gamelogic.h's gbLARiots pair (gamelogic.h:101-102), Pad.h's MousePointerStateHelper, setup.h's Scene, platform.h's
   17 `ps*` and skeleton.h's AppEventHandler. In RenderWare it covers p2define.h's `_rxChaseDependencies` (Android's
   p2define.h:72) and skin.h's `_rpSkinGetAlignedMatrixCache`. These stay where they are.
2. **The SDK module's header.** For RenderWare, Android's RWMBR header or a header named in the SDK's "Automatically
   derived from" lines
   ([11-24-1647 (RW homes)](2026-11-24-1647-the-rw-sdks-public-headers-name-its-per-module-headers-in-their-automatically-derived-from-lines-so-a-renderware-declaration-copy-goes-home-to-one-named-that-way.md)).
   PipelineNodeDestroy moved from p2define.h to p2core.h, its definer's header and Android's home, and p2define.c
   now includes p2core.h.
3. **The defining file's own header.** `_RwD3DDevice` and `dgGGlobals` moved from d3d9rendst.h to d3d9device.h, at
   the end of its `extern "C"` block, so every d3d9rendst.h reader sees them in the same order. For a type, check
   libGTASA's decl_file first: aud52 (#4102) moved `dgGGlobals` and its type on to Android's barwtyp.h, which the
   DWARF names
   ([11-24-2113 (decl_file)](2026-11-24-2113-a-dwarf-decl-file-for-a-renderware-struct-or-typedef-names-its-home-header-ahead-of-the-definers-own-header.md)). The vertex shader
   constants moved from D3D9pipe.h to d3d9vertexshader.h. `_rwD3D9AtomicDefaultLightingCallback` moved from skind3d9.h
   to a new nodeD3D9AtomicAllInOne.h, named after its `.c` as rwd's headers are. TexturePool.cpp's tagged copy of
   `_RwD3DDevice` gave way to an include of d3d9device.h, and its #4061 tag went.
4. **A PC-only name already declared in its definer's own header is home.** Android has no copy to place it by, and
   the definer includes that header, which holds the only declaration: platform.h's psWindowSetText and
   psMouseSetPos (platform.h:26-27, osw.cpp's), win.h's PsGlobal and AllValidWinJoys, and CdStream.h's gCdImageNames
   and nine `CdStream*` names (eecdstream_osw.cpp's). These stay too.

Six rows are the scanner reading an expression as a block-scope prototype, such as script10.cpp's and script11.cpp's
`CVector v(x, y, z);`, TaskPlayer.cpp's three DotProduct calls and Automobile.cpp's CrossProduct. dcl3 took the
scanner from 61 rows to 60. That's 19 in `.c`/`.cpp` files (13 tagged, 6 misreads), and the 41 header rows are all
home or tagged. The scanner skips RenderWare's headers. With them (`~/.cache/gtasa-pc/fm/dcl3/scan_rw.py`), it went
from 76 to 69. The whole table is in `~/.cache/gtasa-pc/fm/dcl3/classify.txt`.

The moves were all same-bytes, and only one fragile function moved. d3d9device.h's moved block is +6 for d3d9convrt's
`_rwD3D9RasterSetFromImage` (8001e0), which narrows its room from -31..+23 to -31..+17. Every cl 13 room stayed as
it was after #4098. dcl3 left two leads:

- effectPipes.h's six MatFX declarations. Android's home is the plugin's internal rpmatfx.h, whose name collides with
  the SDK's public `<rpmatfx.h>`. aud52 (#4102) moved them to plugin/matfx/matfx.h, the header the DWARF and the SDK
  name.
- badevice.h's `_rwDeviceGetHandle`. Android's home is its OpenGL driver's header (baintogl.h), and PC's equivalent
  is d3d9device.h. rwm (#4103) left it, since d3d9device.h would make the core badevice.c include d3d9.h.
