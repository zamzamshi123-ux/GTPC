# build/pch keeps three .pch files per header digest, and the /Od one is written last, so name the /O2 one by pch_path and read waits.py as gaps

Family: tools

**Symptom:** two agents quote different `.pch` offsets for one precompiled body on the same headers. For
CMatrix::GetTranslate, vtg2 quoted 10,661 in #4319 and hld5 0x4cf9 (19,705), and doc70's round 17 left it open
([journal](../journal/2026-11-28-1206-doc70-round-17-holds-that-spread-the-hold-predictor-the-pch-reserve-bound-mobile-only-includes-definition-dies-and-the-pair-finder.md)).
unx settled it (#3750 [7240495026](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7240495026)).
There were two mistakes in 10,661:

- **It's a gap, not an offset.** pcw's `waits.py` prints `(name, poff - s)` for a P hold: the `.pch` offset minus the
  own body's `ex` offset. vtg2's line was GetPosition at `ex` 0x231c, `('?GetTranslate@CMatrix@@...', 10661)`.
- **It was read on the wrong `.pch`.** tools/build.py's `pch_path` keys a `.pch` on its flags, so build/pch holds three
  per header digest: the C one (no CMatrix), the matching /O2 one, and an /Od one. compile_source makes the /Od one for
  its `/Od` `borrow_keys` compile, and writes it last. `ls -t | head -1` picks it, and so can pcw's `offprobe.py`
  (`glob(build/pch/*.pch)[0]`, directory order). 0x231c + 10,661 = 0x4cc1, which is GetTranslate's offset in the /Od
  `.pch`. On the /O2 one the gap is 0x4cf9 - 0x231c = **10,717**.

doc71 read both on main 694d8103f, after #4332 moved Streaming.h in the precompiled header (unx's `fm/unx/off.py`; the
build wrote them at 15:29:21Z and 15:29:26Z):

| body | /O2 `.pch` 050705fc0f440dfa | /Od `.pch` 7eb8c34a455555e3 |
|-|-|-|
| CMatrix(float) | 18,771 (0x4953) | 18,715 (0x491b) |
| CMatrix::GetTranslate | 19,705 (0x4cf9) | 19,649 (0x4cc1) |

Both bodies come ahead of Streaming.h's old place (matrix.h is src/Game/precompiled.h's fifth include, :42; Streaming.h was after TxdStore.h, :45), so #4332 left them
where they were on 6a2f24a0de574344. unx's `pchcmp.py` on the two flavours: the same 368 bodies, the /Od offsets 0 to
60 bytes lower (224 bodies -56, 62 bodies -60, 39 at 0, the rest -4 to -52, growing from 0x1374 on). So an /Od gap is
understated by up to 60 bytes, and a hold decision flips only where the gap is within 60 of 0.

**Try:** name the `.pch` the way the build does, `pch_path(compiler(source)[1], '.cpp')` (tools/build.py:792 and
:719), never by `ls` or `glob`, and quote `waits.py`'s number as a gap with the offset beside it. What it changed:

- **#4319's conclusion stands.** GetPosition is held under either `.pch` (+10,717 or +10,661), and `waits.py` gives
  the same 46 HELD on both. Only the quoted figure was wrong, in #4319's body and comment and in doc70's
  [mobile-only include file](2026-11-28-1157-an-include-that-no-pc-inline-body-dereferences-can-be-a-mobile-only-edit-so-check-which-bodies-libgtasas-dwarf-inlines-its-members-from.md),
  fixed in place here. The source comment (src/Game/Task/TaskCollisionResponse.h:4-11) quotes no number.
- **hld3's six gaps and hld5's are right.** They used the matching `.pch`. unx re-measured them on main's IL: WeaponInfo
  13,284, cover 8,885, fluff 18,603, watercannon 7,485, IplStore 12,585 and Physical 9,970 are unchanged. Of hld5's,
  only the three CRect ones moved, with #4321's CRect bodies (font 14,836 → 14,989, loadingscreen 4,244 → 4,397,
  QuadTree 45,104 → 44,649), and all three are still held.
- **own18's Placeable bound was the /Od one**: `CMatrix(float)` at 18,715, where the /O2 `.pch` has 18,771. The gap is
  60 bytes, not 116 (plc, #3751 [7240901385](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7240901385),
  and [the line record file](2026-11-28-1540-an-il-line-record-takes-one-byte-of-line-below-line-128-and-three-from-128-on-so-a-pch-gap-hold-depends-on-the-files-line-numbers-not-only-its-order.md)).
  No doc in the repo quoted 18,715. It's in own18's #3751 comment 7239744375.
- uil2's journal ([11-28-0542](../journal/2026-11-28-0542-uil2-per-unit-il-gaps-ahead-of-the-precompiled-copies-and-clothesbuilders-octtree-h.md))
  has GetTranslate at "P 0x4ce8", a third value that neither flavour has on a recent main (the 11-25 ones had 0x4b44
  and 0x4b7c). It's probably another tool's anchor. unx didn't chase it.
