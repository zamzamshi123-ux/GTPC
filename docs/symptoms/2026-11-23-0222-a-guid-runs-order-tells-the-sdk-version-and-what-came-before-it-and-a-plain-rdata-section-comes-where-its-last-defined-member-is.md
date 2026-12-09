# A GUID run's order names the SDK's headers, and a file's plain `.rdata` comes where its last definition does

Family: data

**Symptom:** a run of a GUID library's GUIDs inside a game object's `.rdata` (data-layout.txt lists them displaced
between two objects, or inside one) is in neither the library member's order nor one header's: osw.cpp's 388 at
872ef8-874738 are control.h's 18 and then uuids.h's 370 (ksuuids.h's in the middle, where uuids.h includes it), read
last to first, but without uuids.h's 12 DirectDraw GUIDs. Elsewhere such a run comes ahead of the file's
MAX_HORIZ_MOUSE_ACCEL (osw.cpp, IplStore.cpp's DirectInput ones) or after it and its own constants (carctrl.cpp's
DirectPlay Lobby ones after its 1.0 and 49.0).

**Try:** compare the run, last address first, with each candidate header's definition list (a regex over
`DEFINE_GUID`/`OUR_GUID_ENTRY`, then `difflib`): the DirectX 9.0b SDK's control.h and uuids.h give osw.cpp's 388 exactly
and the Platform SDK's prerelease ones miss 79; what's missing is what a guard left out (uuids.h's `#ifndef
__DDRAW_INCLUDED__` block, as ddraw.h was read first). Then compile the file and list its `.rdata` symbols in section
table order (coff.Object over build.compile_source's object): under the precompiled header cl writes the last
definition first, and the file's plain `.rdata` (MAX_HORIZ_MOUSE_ACCEL, HEADER_CONST_3_6 and its own constants) is one
section that comes out where its last-defined member would, so GUIDs ahead of MAX_HORIZ_MOUSE_ACCEL were read after
every plain constant, and GUIDs after the file's own constants were read before those were defined.
