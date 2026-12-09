# 2026-11-21: lib12, LIBCPMT's `_Iosb` constants placed, and what's left of the libraries (#2745)

**Done:** 85839c-858438 is `string.obj`'s 39 4-byte COMDATs (sections 3-41: `_Iosb<int>`'s `end` ... `skipws` and
`_Locbase<int>`'s `none` ... `collate`), in its section order. They're `LIBCPMT-data.csv` rows now, and
`asm/rdata/00858380.asm` keeps only its first 0x1c bytes of zeros. docs/third-party.md lists what's left of each
library in asm/, and why.

**Learned:**

- These aren't LIBCMT's control-word tables: VS.NET 2002's LIBCMT.LIB has none of those bytes. LIBCPMT.LIB's
  iostream members all have them as header COMDATs; `string.obj` is the one the game links. No compiled game object
  has them (none includes `<string>` or `<ios>`). Nothing reads them, as nothing reads the dxguid.lib GUIDs after them.
- 858378-85839c (0x24 zeros), 88df44-88dfb0 (0x6c) and 8a5a4c-8a5a80 (0x34) are no section of LIBCMT, LIBCPMT or
  DELAYIMP; the retail exe has zeros there too.
- The delay-load IAT (8e3ebc-8e3ee0) is placed already (`imports-data.csv`); only its hint/name table stays asm.
- d3d9.h's 17 IIDs (859704-859814) are only in d3dx9.lib's `init.obj` (and RenderWare's rpworld.lib's copy), whose
  other 54 GUIDs aren't in the exe, so a game file defined them under INITGUID, entryexits.cpp or gamelogic.cpp by
  position. `IID_IAMFilterGraphCallback` (874738) is strmif.h's `EXTERN_GUID`, in no library: osw.cpp's by position.
  Nothing reads either. The EAX GUIDs (85eedc-85f03c) need the EAX SDK, which deps/ doesn't have.

**Next:** the data pass (#2746) can include the SDK headers in those files, as #3504 did.

**Gates:** see the pull request. data-coverage.py on eeb8045ec and after: `.rdata` 0xe7e bytes in 39 files to 0xde2 in 39;
`.data` and `.bss` unchanged. The counts in docs/third-party.md are with #3682 (the commons) too.
