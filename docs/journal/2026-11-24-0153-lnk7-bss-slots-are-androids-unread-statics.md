# 2026-11-24: lnk7, three .bss gaps LINK closes are Android's unread statics (#3736)

**Job:** lnk7's end-to-end audit of LINK 7.0's link under `link7.py --emulate-order --emulate-copies`: with function
order and the copies the original lacks emulated, every place where LINK's address for a name minus the original's
changes (`drift_points`). In `.bss` three came from a section LINK lays out smaller than the original's: ld places
each piece by its row and never needed the bytes nothing reads, LINK puts each object's section right after the last.

**Done** (each by Android's file; nothing on PC reads the new ones, the build is the same bytes):
- *Draw.cpp:* Android's `gnNumSimple` and `gnNumMLO` (Draw.cpp:19-22). The original's .bss has 8 bytes nothing
  refers to at c3ef90-c3ef97, between CustomRoadsignMgr.cpp's 0xc and `ms_fLODDistance`; as plain globals defined
  last they come first (the precompiled header lays out the last defined first). The rows: CustomRoadsignMgr.cpp's
  is 0xc, Draw.cpp's starts at c3ef90 (`_gnNumMLO`, 0x28).
- *cover.cpp:* Android's `CCover::bRenderCoverPoints` (cover.cpp:26). The section is 8-aligned and its code reads
  `m_aPoints` at c197c8, 0x24 after `m_NumPoints` (c197a4): cl's object had 0x28, with 4 bytes of padding, and ld
  only gave c197c8 by config/aliases' `_ZN6CCover9m_aPointsE`, so under LINK `m_NumPoints` was 4 early and
  `m_aPoints` right. With the bool defined (a plain global, so first), the section starts at c197a0 and both are
  the original's. The row starts at c197a0 (0xb20), TaskTypes.cpp's is 0x1c. dat11's note that the section had no
  room for it was ld's view: the room is at c197a0, between TaskTypes.cpp's .bss and the row.
- *mblur.cpp:* Android's `CMBlur::ms_bJustInitialised` and `pBufVertCount` (mblur.cpp:8-9; mblur.h declares both).
  The original has 4 bytes nothing reads at c73c50, ahead of `pFrontBuffer`, and the dword at c73c5c that was
  `mblurUnreferencedWord`: defined `pBufVertCount`, `Drunkness`, `pFrontBuffer`, `ms_bJustInitialised`, they come
  out as c73c50-c73c5f. The rows: mblur.cpp's starts at c73c50 (0x14), lightning.cpp's is 4.

config/link.txt's slots for the three rows have the rows' addresses.

**Measured** (`link7.py --emulate-order --emulate-copies --compare`'s drift points in `.bss`, the commons apart):

| | before | after |
|-|-|-|
| cover.cpp | c197a4 -4, back to 0 at c197c8 | in place |
| Draw.cpp | c3ef98 -8 | in place |
| fluff.cpp | c6e988 -0x10 | c6e988 -8 |
| mblur.cpp, occlusion.cpp | c73c54 -0x14, c73ca0 -0x10 (8-aligned) | no change of their own: fluff.cpp's -8 runs on |
| asm/'s event.cpp data, protCheck.cpp | c8cdbc -0x14, c8cde8 +8 | c8cdbc -0xc, c8cde8 +0x10 |

**Left:**
- fluff.cpp: 8 bytes nothing refers to at c6e980-c6e987, after credits.cpp's 5 and ahead of
  `fluffUnreferencedWord`. Neither Android's credits.cpp nor its fluff.cpp has another global that would come
  there (`CScrollBar::TonightsEvent`, the one fluff.cpp defines and ours doesn't, is defined before
  `deletingEscalator`, so it would come after it).
- event.cpp's .bss is still asm/'s (00c8cdbc, docs/data-left.md), and LINK takes event.cpp's own 0x18 of header
  constants as well (+0x18). WeaponInfo.cpp's .bss ends at c8cdb8 and asm/'s starts at c8cdbc, so the original's
  event.cpp section starts at c8cdb8: Android's `LastFiveKeyPresses[5]` (20 bytes, data-left's open item) fills
  c8cdb8-c8cdcb exactly, ahead of the header constants at c8cdcc.

**Gates:** see the pull request.
