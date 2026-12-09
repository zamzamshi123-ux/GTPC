# A selectany GUID comes ahead of its file's `.rdata` when defined after the headers, so it belongs to the next file

Family: data

**Symptom:** a run of GUIDs (`<initguid.h>`'s DEFINE_GUID or strmif.h's EXTERN_GUID, selectany COMDATs) sits in the exe
between one file's last string and the next file's `MAX_HORIZ_MOUSE_ACCEL`, so it could be either file's: d3d9.h's and
ddraw.h's 859604-859814 between entryexits.cpp and gamelogic.cpp, strmif.h's 874738 ahead of osw.cpp's 874748.

**Try:** it's the second file's. cl writes a file's data ahead of its functions' COMDATs (strings, `__real@`, vtables), so
the GUIDs can't follow the first file's strings: defined at the end of entryexits.cpp, they're its object's first
sections, ahead of its own `.rdata`. Under the precompiled header data is written last defined first, so GUIDs included
after the game's headers come out ahead of the header constants' `.rdata`, and included at the very top, after it.
gamelogic.cpp and osw.cpp include the SDK headers after their game headers, and their objects then have the exe's order
(dat13, 2026-11-21). CustomBuildingDNPipeline.cpp's d3dx9.h GUIDs, which the exe has after its MAX_HORIZ_MOUSE_ACCEL,
still come out ahead of it in our object, as its include is after Camera.h: rows place them by address either way.
