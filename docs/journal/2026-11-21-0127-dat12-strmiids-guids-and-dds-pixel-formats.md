# 2026-11-21: dat12, strmiids.lib's same-value GUIDs and d3d9dxttex.c's DDS pixel formats (#2746, #2745)

**Done:**
- **strmiids.lib's GUIDs.** 23 GUIDs between the placed strmiids.obj rows stayed in asm/rdata because each shares its
  value with another (data-rows.py and library-data.py can't tell same-value GUIDs apart, #3504's lesson): e.g.
  `_FORMAT_VIDEOINFO2` and `_FORMAT_VideoInfo2`, the `CLSID_C*ClassManager`/`*Category` pairs, `_CLSID_FilterGraph`
  and `_CLSID_FilgraphManager`, `_TIME_FORMAT_NONE` (GUID_NULL's zeros). Each fills a gap of the member's section
  numbering between two placed rows 16 bytes per section apart, with the same bytes as the exe, so its row is the
  member's section there. 873ee8, which osw.cpp's CreateVideoPlayer reads, is section 735, `_CLSID_FilterGraph`;
  strmiids.obj's `_CLSID_FilgraphManager` (IDA's name for 873ee8, which osw.cpp used) is 874668. With both placed,
  try-func.py reports the reference going to another name, so osw.cpp now says `CLSID_FilterGraph` (same value, same
  bytes) and its alias is gone. Nine asm files are gone.
- **d3d9dxttex.c's DDSPF table.** 887bd0-887d10 is the SDK object's `.rdata` ahead of rcsid: ten `DDSPF_*` pixel
  formats (DXT1-5, A8R8G8B8, A1R5G5B5, A4R4G4B4, R8G8B8, R5G6B5), with the names and values the object has.
  Nothing reads them. They're defined ahead of rcsid, with a struct of DDPIXELFORMAT's layout whose names are ours,
  and `data-rows.py --grow` moved the row to 887bd0. The 4 zeros before them (887bcc) are uuid.lib's
  `IID_IUnknown` slot's, as the room before a section is the slot before it (symptom 2026-11-21-0055).

**Left in this area:** 874738 is `IID_IAMFilterGraphCallback`'s value (strmif.h's `EXTERN_GUID`), which no library
in deps defines. A unit compiled with INITGUID has it, the last before osw.cpp's `.rdata`, and which unit that is
isn't known. 859704-859814 is d3d9.h's 17 IIDs in reverse definition order, after a run of ddraw.h's that dxguid.lib
has rows for, between entryexits.cpp's and gamelogic.cpp's `.rdata`. So a unit with INITGUID that includes ddraw.h
and d3d9.h sits there, and none of ours does. Both stay.

**Gates:** see the pull request. data-coverage.py on 9785fd46f and after: `.rdata` 0x1442 bytes in 62 files to 0x118e in 52.
