# 2026-11-21: dat13, the SDK GUIDs of gamelogic.cpp and osw.cpp (#2746)

**Done:**
- **gamelogic.cpp:** 859604-859814 is ddraw.h's 16 GUIDs and d3d9.h's 17 IIDs, made by `<initguid.h>` (selectany),
  IID_IDirectDrawGammaControl first and IID_IDirect3D9 last: cl's reverse definition order, so d3d9.h came in first.
  The file includes `<windows.h>`, `<initguid.h>`, then the DirectX 9.0b SDK's d3d9.h and ddraw.h, after the game's
  headers. The ddraw half was placed from dxguid.obj (lib12's rows in `config/libraries/dxguid-data.csv`); its 16 rows
  move to gamelogic.csv, and osw.cpp's alias for `_IID_IDirectDraw7` goes, as the name is now gamelogic.cpp's own.
- **osw.cpp:** 874738 is strmif.h's one `EXTERN_GUID`, `IID_IAMFilterGraphCallback`, which is defined (selectany)
  wherever strmif.h is included. osw.cpp includes the DirectX 9.0b SDK's strmif.h after the game's headers.
- **tools/vc7.py:** the SDK's `Include` folder is last on cl's INCLUDE path, for strmif.h's own `#include <ddraw.h>`.
  It's last, so that a name the Platform SDK has too (basetsd.h) is still found there first. So no other file's compile
  can change: an `#include <...>` that reached the SDK's folder would have failed to compile before. The compile
  cache's key doesn't cover INCLUDE, which is right here for the same reason.

asm/rdata/00859704.asm and 00874738.asm are gone: `.rdata` 0x120 bytes and 2 files fewer (data-coverage.py: 0xe7e in 39 to 0xd5e in 37 before lib12's #3682/#3684, 0xcc2 in 37 on the rebased tree).

**Which file:** lib12 had it between entryexits.cpp and gamelogic.cpp. Our objects say gamelogic.cpp. cl writes a file's
data ahead of its functions' COMDATs (strings, `__real@`, vtables), so entryexits.cpp's GUIDs couldn't come after its
strings, where the exe has them: defined at the end of entryexits.cpp, they're its object's first sections, ahead of its
own `.rdata`. Under the precompiled header a file's data is written last defined first, so GUIDs defined after
gamelogic.cpp's headers come out ahead of its header constants: gamelogic.obj is then GUIDs, `.rdata`
(MAX_HORIZ_MOUSE_ACCEL), `__real@`s, the exe's order. Defined first (at the top) they come after the `.rdata`.
osw.cpp's GUID is the same: after Camera.h, ahead of the file's `.rdata`.

**`<windows.h>` first:** with `<initguid.h>` ahead of it, windows.h's own headers make their GUIDs too
(IID_IPrintDialogServices, GUID_DEVINTERFACE_*), which the exe doesn't have.
