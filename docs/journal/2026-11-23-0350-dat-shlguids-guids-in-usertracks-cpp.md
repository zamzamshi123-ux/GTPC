# 2026-11-23: dat, ShlGuid.h's GUIDs defined in UserTracks.cpp, as the original's `.rdata` has them (#3736)

**Done:** UserTracks.cpp reads ShlGuid.h under INITGUID (`<initguid.h>`, `<shlguid.h>`, then `<shlobj.h>`, which
reads ShlGuid.h itself only without INITGUID), with Frontend.h ahead of them. The 145 GUIDs at 860178-860a88 move
from config/libraries/uuid-data.csv (Uuid.lib's shguids.obj) to config/data/Game/Audio/UserTracks.csv, and
`CLSID_ShellLink` and `IID_IShellLinkA`, which the file calls with, are its own definitions (their aliases go, their
labels move to config/labels). No byte of the build changes.

The evidence is the original's `.rdata`: those GUIDs sit inside UserTracks.cpp's run (its MAX_HORIZ_MOUSE_ACCEL and
the Windows Media GUIDs at 85f43c-860178, then these, then its strings from 860a88), and LINK lays an object's
`.rdata` out in one run, where a library's member would come after every object. Under INITGUID, cl 13 emits
ShlGuid.h's 145 (isguids.h's `IID_IUniformResourceLocatorA`/`W` and `CLSID_InternetShortcut` among them) exactly in the
original's order: the reverse of the header's, as cl emits a later definition first, so ShlGuid.h has to come before
wmsdk.h, whose GUIDs come first. Read before Frontend.h, INITGUID also defined DirectInput's 51 (dinput.h, through
controllerconfig.h), which the original has at 858634, among the first objects' data, not in this run: so dinput.h
was read before INITGUID, as Frontend.h ahead of the block gives.

`link7.py --compare` (origin/main 2d4848401 / after):
- by output section: .rdata (0003) 272 of 347 / 272 of 346 (shguids.obj is no longer an object of the link);
- by input section group (#3866's measurement): `.rdata` 267 of 337 / 268 of 336: UserTracks.cpp's symbols are all
  laid out as the original's (its 7 `sa-utrax.dat` strings were displaced after shguids' GUIDs), and Uuid.lib's
  shguids.obj is no longer pulled; `.data` 216 of 218 and `.bss` 239 of 241 either way.

**Learned:**
- A GUID library's GUIDs that the original has inside a game object's `.rdata` run were defined by that file under
  INITGUID, and cl emits a header's selectany GUIDs in the reverse of their definitions, so the run's order says
  which headers were read under it and in which order. strmiids.lib's 385 inside osw.cpp's run (872ef8-874738,
  with one of ieguids'), dxguid.lib's DirectPlay ones between carai.cpp's and carctrl.cpp's, its Direct3D 8 ones
  between Shadows.cpp's and birds.cpp's, and DirectInput's at 858634 are the same kind, not done here.

**Gates:** all seven passed (build.py `matches`, original 23343eaae1b8ec10, patched equal, try-func --all 0 failed, --nonmatching --link-only built, check-relocation 0 unexplained, link7.py --nonmatching --check exit 0).
