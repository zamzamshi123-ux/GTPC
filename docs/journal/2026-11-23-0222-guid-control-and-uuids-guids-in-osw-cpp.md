# 2026-11-23: guid, control.h's and uuids.h's GUIDs defined in osw.cpp, as the original's `.rdata` run has them (#3736)

**Done:** osw.cpp reads the DirectX 9.0b SDK's control.h and uuids.h under INITGUID, after strmif.h (`<initguid.h>`,
then the two), in place of `<prerelease/control.h>` at its top. The 388 GUIDs at 872ef8-874738 move from
config/libraries/strmiids-data.csv to config/data/Game/win/osw.csv; Uuid.lib's ieguids.obj row at 874338
(`BFID_RGBA_32`, the same bytes as `MEDIASUBTYPE_ARGB32`, which nothing names) goes, as that address is osw.cpp's now.
`IID_IMediaControl`, `IID_IMediaEventEx` and `IID_IVideoWindow`, which the file calls with, are its own definitions:
their aliases are removed, and the 11 labels the library rows had go to config/labels. No byte of the build changes.

The evidence is the original's `.rdata`: those GUIDs sit inside osw.cpp's run, between its AppClassName string
(872ed8) and its IID_IAMFilterGraphCallback (874738, strmif.h's one EXTERN_GUID) and MAX_HORIZ_MOUSE_ACCEL, where LINK
would put a library member's after every object. Read last address first, they are control.h's 18 GUIDs
(LIBID_QuartzTypeLib to IID_IAMStats) and then uuids.h's 370, ksuuids.h's 50 among them where uuids.h includes it,
less uuids.h's 12 DirectDraw ones, which its `#ifndef __DDRAW_INCLUDED__` leaves out when ddraw.h came first (osw.cpp
reads `<prerelease/ddraw.h>` second). The DirectX 9.0b SDK's control.h and uuids.h give that list exactly; the
Platform SDK's prerelease ones miss 44 of uuids.h's (the VMR9, DX9 render target, stream buffer and encoder API GUIDs).
Compiled, cl 13 emits osw.cpp's `.rdata` as the original has it: the AppClassName string, the 388 in the original's
order, IID_IAMFilterGraphCallback, then the plain section with MAX_HORIZ_MOUSE_ACCEL. As cl writes the last definition
first, the two headers come after strmif.h and after Camera.h's constants.

`link7.py --compare`, origin/main a6c708b58 / this PR:
- by input section group: `.rdata` 269 of 336 / 271 of 336 (osw.cpp is laid out, and strmiids' GUIDs are no longer
  displaced among it); `.data` 216 of 218 and `.bss` 239 of 241 either way;
- by output section: .rdata (0003) 273 of 346 / 275 of 346.

**Learned:** see the symptom file of this entry. strmiids.lib is still pulled, for IID_IGraphBuilder and
IID_IMediaSeeking (strmif.h's MIDL IIDs, which no header defines), which the original has among the library data.

**Gates:** all seven passed (build.py `matches`, original 23343eaae1b8ec10, patched equal, try-func --all 0 failed, --nonmatching --link-only built, check-relocation 0 unexplained, link7.py --nonmatching --check exit 0).
