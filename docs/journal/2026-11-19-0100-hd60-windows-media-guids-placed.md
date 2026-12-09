# 2026-11-19: hd60, the Windows Media Format SDK's GUIDs and strings from its headers (#2746)

**Done:** UserTracks.cpp and AEWMADecoder.cpp include the Windows Media Format 9 SDK's `wmsdk.h` from `deps/wmfsdk9`
(#3327) by a relative path, as the d3d9.h ones do, and `data-rows.py` placed what it gives:

- `.rdata` 85f440-860178, 173 sections: `wmsdkidl.h`'s 139 GUIDs and `drmexternals.h`'s 28 `g_wszWMDRM_*` wide
  strings (and six `wmsbuffer.h` GUIDs after them). They're UserTracks.cpp's in the original: they come right after
  its `MAX_HORIZ_MOUSE_ACCEL` (85f43c) and before its strings (860a88), in its object's section order, every one.
- `.data` 8cbab8, UserTracks.cpp's own section: `drmexternals.h`'s 28 `static const WCHAR *` pointers, then
  `audioFileTypes`, now defined with the asm's values (it was `extern`).
- `.data` 8cc208, AEWMADecoder.cpp's own section: the same 28 pointers, nothing else. So AEWMADecoder.cpp included the
  headers too; its hand-written interfaces went for the SDK's.

`asm/rdata` lost 0085f440_WMT_DMOCATEGORY_VIDEO_WATERMARK.asm (18,343 bytes of text), `asm/data` 008cbab8.asm and
008cc208.asm (4,305). data-coverage.py: `.rdata` in asm/ 0x6d54 bytes in 141 files to 0x601c in 140, `.data` 0xe712
to 0xe5d2. Neither file is count-fragile, and both still match whole.

**Learned:**
- `wmsdkidl.h` defines its GUIDs with `EXTERN_GUID`, which RpcNdr.h makes a `selectany` definition for any cl from
  11.00 on: `<initguid.h>` isn't needed, and every file that includes the header has all 139.
- The strings come last defined first (`DRMHeader.SubscriptionContentID` first, `Play` last), the pointers in the
  header's order. The `g_wszWM*` arrays (`static const WCHAR[]`) aren't in the exe, and cl drops them too.
- 11 sections' bytes are in the block more than once: `L"Play"`, `L"Backup"`, `L"Transfer.SDMI"`... end longer strings,
  `WMMEDIASUBTYPE_WMAudioV2/V7/V8` are one GUID, and so are `IID_INSSBuffer` and `IID_IWMSBuffer`, and
  `WMFORMAT_MPEG2Video` is another one's. data-coverage.py now takes such a section where its object's section before
  it ends, if its bytes are there.
- data-rows.py gave the GUIDs and strings to AEWMADecoder.cpp, the first object with them in our link order. Moved to
  UserTracks.cpp, the build doesn't match: AEWMADecoder.cpp's references go to its own copies. Left with
  AEWMADecoder.cpp, UserTracks.cpp's `.data` needed alias rows for the 28 strings (`??_C@_1...,aPlay`) for the same
  reason. Both are in decompiling.md now.
- 20 `.rdata` and 21 `.data` sections of other files are placeable on main too (data-rows.py's list); they were left
  for their own changes.
