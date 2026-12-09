# LINK 7 image bytes follow the copy each object's shift starts from, not the count of copies, so rank by anchor and charge refused functions to the callee

Family: tools

**Symptom:** a census by copies out of order says one object has 42 rows and another one, but the LINK 7 image
(`build.py --link-only --link7`, bytes differing from the compact exe) says the one-row object costs as much. On
863a54d38 (after #4346), streaming.obj had 20,254 of the image's 89,953 differing bytes, and nearly all of them came from
**one 32-byte copy**: CStreaming::RequestAnimations, which ours writes at 40c180 and the original at 407120, right
after RequestTxd (407100). Everything from 407440 to 40c180 sits exactly -32 bytes from the original's address, so every
byte of it and every reference into it differs. This is the image-wide form of
[the 155 Camera functions one 16-byte copy shifted](2026-11-28-1540-one-16-byte-copy-out-of-place-shifted-155-camera-functions-by-0x10-so-rank-a-misplaced-copy-by-the-span-it-shifts-not-its-size.md).

**Try:** attribute the image's bytes before choosing what to work on. cen10 (#3750
[7245779390](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7245779390); zsrv's scratch
`fm/cen10/kit/`) wrote two tools for it:

- `imgattr.py` gives each differing byte a class: **shift** (inside a function LINK put at another address), **ref**
  (an abs32 or rel32 to a moved symbol, the same in both images apart from the target, charged to the target's object)
  or **other**. Per object, it finds the anchor: the copy where the longest run in the original's order (LIS) breaks.
  On 863a54d38: shift 80,069, ref 6,269, other 3,615.
- `sim1.py` tries the best single move per object and counts the bytes that land at the original's address.

Its anchors, by bytes per move:

| | object | the anchor copy | bytes into place |
|-|-|-|-|
| A | streaming | RequestAnimations, 32 bytes (40c180, the original's 407120) | ~19,680 |
| B | pathfind | RemovePathRegion, 32 bytes (44d080, the original's 44e4c0) | ~5,216 |
| C | cover | CPointList() | ~2,128 |
| D | AnimBlendNode | InitSlerp | ~1,536 |
| E | handy | GETANIMHIERARCHYFROMATOMIC, ahead of GetSkinHierarchy | ~1,000 |
| F | AEWMADecoder, AEStaticChannel_PC | one `??_E`/`??_G` copy each | 688, 432 |
| G | 2dEffect, AEAmbienceTrackManager | one constructor copy each | 752, 496 |

A to G add up to about 32 KB of 89,953. The anchor isn't a fix: what holds each one was worked on next
([held partner](2026-11-29-0217-cl-13-holds-the-first-precompiled-call-cycle-partner-a-function-references-so-a-held-partners-copy-says-which-reference-came-first-and-requestanimations-needs-an-invented-one.md),
[different content](2026-11-29-0217-copies-held-in-the-original-by-no-text-of-their-unit-say-the-originals-precompiled-header-held-other-bodies-for-those-units-and-no-single-list-change-reproduces-it.md)).
Measured, A is what cen10 said: rqa's FAKEMATCH form (#4349) takes the image from 89,953 to **70,504** (-19,449) and
streaming.obj's share from 20,254 to 1,530, with Init at the original's 407460.

**The other class is someone else's.** The maintainer's cpo5 found that `other` is mostly the SecuROM pass's refused
functions, whose bytes belong to their moved callees' objects
([cpo5's journal](../journal/2026-11-29-0045-cpo5-census-after-the-second-pch-three-work-packages-and-the-securom-pass-refusals-knock-on-bytes.md),
refused.py). wp5's MemoryMgr change (#4353, FAKEMATCH #4351) bore it out: 3 copies (220 → 217) took the image from
87,701 to **85,320** (-2,381) and the refusals from 44 to 40, as Malloc and Free went back to their addresses
([wp5's journal](../journal/2026-11-29-0059-wp5-memorymgr-heap-statics-defined-in-the-unit-as-fakematch-4351.md)). On
4c3f07902 (doc73) the link prints 32 refusals for the compact exe and 8 for the patched one.

So rank work by the bytes an anchor moves, and check the callees of the refused functions before calling an object's
bytes its own. The census by cause (cen6, cpo5's cen.py) still says *why* a row is out; the image says *what it costs*.
