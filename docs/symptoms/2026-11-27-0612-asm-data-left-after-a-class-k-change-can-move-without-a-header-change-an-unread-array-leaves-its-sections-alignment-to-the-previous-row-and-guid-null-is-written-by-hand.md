# asm data left after a class K change can move without a header change, an unread array leaves its section's alignment to the previous row, and GUID_NULL is written by hand

Family: data

**Symptom:** data files left in asm/ that an earlier pass could only place with a precompiled-header change, or that
have no label to name them. Three went in #4224 (dat, 2026-11-27; aud98 passed it), with the same bytes: asm/'s data
went from 0x7c6 to 0x72a bytes, and asm/bss is gone.

**Try:**

- **Re-try a left file after a class K change.** CDecisionMakerTypes' three arrays (c0afe0) are Android's three
  definitions at Android's place (its PedIntelligence.cpp:1690-1692, ahead of LoadEventIndices; main's
  PedIntelligence.cpp:1810-1813), and LINK 7 lays them out as the original's: `m_types` c0afe0, `ScriptReferenceIndex`
  c0aff4, `m_bIsActive` c0b01c, then `m_pPedDecisionTypes` c0b030 and the two scanner statics at c0b034 and c0b038.
  crS (2026-11-21) needed PedIntelligence.h in the precompiled header because `ms_fThresholdDotProduct` and
  `m_sDeadPedWalkingTimer` were plain then and came ahead of the arrays. Since #4120 they have zero initialisers (class
  K; main's PedIntelligence.cpp:62-63), which puts them after the plain chain. The chain is the reverse of first touch
  under `/Yu`, and it's the same order whether the definitions or PedIntelligence.h's inlines touch them first. The row
  grew with `data-rows.py --grow` (c0afe0, 464 bytes). libGTASA's DWARF lists the three in the same order, 20, 40 and
  20 bytes at libGTASA's 9efb30, 9efb44 and 9efb6c.
- **An unlabelled block can be an unread global from the DWARF, with its section's alignment ahead of it.**
  bss/00c73c64 (60 bytes, no label, so the original never read it) sat between mblur.cpp's `.bss` and occlusion.cpp's.
  mblur.cpp already defines all of libGTASA's mblur globals. It's occlusion.cpp's `RwIm2DVertex vertexbufferT[2]`
  (Android's occlusion.cpp:99; libGTASA's DWARF occlusion.cpp:176, external, at libGTASA's a46e2c; main's
  occlusion.cpp:106-109): 56 bytes on PC's 28-byte vertex at c73c68, the first of occlusion.obj's `.bss` as the last
  defined. The 4 bytes at c73c64 are the alignment of occlusion.obj's 8-aligned `.bss` (0x5d48 bytes) after mblur.obj's
  4-aligned 0x14, so they go in mblur's row (config/data/Game/Renderer/mblur.csv's c73c50, 20 to 24 bytes): data-rows.py
  runs each row to the next one, with the zeros between as its fill.
- **A GUID no header defines as data is written out.** rdata/00859150 is GUID_NULL, 16 zeros ahead of dsound.h's run
  of GUIDs. No header under deps/ (the DirectX 9.0b SDK, the Platform SDK and its prerelease headers, the WMF SDK, VC6)
  defines it as data under INITGUID: CGuid.h only declares it `extern`, ks.h makes it a `__uuidof`, and dsound.h only
  names it (DS3DALG_DEFAULT).
  Uuid.lib's copy would be among the libraries' data, so a game file defined it. main's conversations.cpp:46-49 has
  `DEFINE_GUID(GUID_NULL, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0);` after dsound.h, and LINK puts `_GUID_NULL` at 859150,
  ahead of `_GUID_DSCFX_SYSTEM_NS` at 859160. Whether a hand-written definition is fine untagged is the maintainer's
  call (#2746 7210839183).
- **A unit's `.data` is in definition order under `/Yu`** (measured for the movie tool's tables): a table defined at
  the end of Camera.cpp came out last, at +0x8c0 of 0x964, and an `extern` declaration at the top didn't move it. So
  Camera.cpp's copy has to be defined ahead of `gPlayerPedVisible` (main's Camera.cpp:224), about 27 symbols ahead of
  its fragile functions, which Camera's room (-1..+11) can't take. [data-left.md](../data-left.md) has the verdict on
  every file left.
