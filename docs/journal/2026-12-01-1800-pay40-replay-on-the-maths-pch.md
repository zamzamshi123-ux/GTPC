# 2026-12-01: replay.cpp on the maths `.pch`, with its two copies-only include lines (#4475)

**Done:** replay.obj's 3 copies out of order are in place. They come in place once AnimManagerData.h is Android's
(#4737). Three changes:
- replay.cpp moves from SHORT_PCH_UNITS to MATHS_PCH_UNITS. This is a `.pch`-list change, under the user's 2026-12-01
  go-ahead.
- AnimBlendAssocGroup.h is now included after player.h.
- AnimManager.h is now included after AnimBlendAssociation.h.

The two include lines are copies-only (the 12:43Z ruling). Placed there, replay.obj's run has CAnimBlendAssocGroup's,
CAnimBlendAssociation's and CAnimManager's copies in the original's order, which is AnimManager.obj's own run order.
`rw2` found the form, and `pay40` landed it.

Measured on #4737's head 82e711bb1 (main 679c12c5f + R5):

| | #4737 | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too), twice |
| copies out of order (cen6 on the LINK 7 maps) | 42 in 16 objects | **39** in 15 (replay 3 -> 0) |
| own functions out of place | 0 | 0 |
| `.text` in place (LINK 7) | 0x42a642 | 0x42a6fd |
| LINK 7 image (`--link-only --link7`) | 4,109 bytes differ | **3,872** |
| strict | 19,962 byte-exact, 0 SUSPECT | 19,983, 0 SUSPECT |
| `.bss` (bssdump) | | 0 of 1,036 objects differ |

try-func --all gives 0 failed, `--nonmatching` builds, check-relocation finds 0 bytes, data coverage is 0x0 of 0xc3,
pairreg fixes 2 pairs and reverses none, no non-`.text` symbol moves, and `gen-ide.py --check` passes. objcmp: only
replay.obj changes (its copies' order and EH label numbers). replay.cpp hosts no count-fragile function, and cwprobe
--full's rooms are #4737's.

**Learned:**
- Under precompiled_short.h, AnimManager.h is precompiled, so its copies come ahead of the unit's own run.
- Under the maths header the unit parses AnimManager.h itself, at its include line. Before #4737 player.h (through
  replay.h) still pulled AnimManager.h in at its line 6, so the move alone couldn't place them.

**Next:** the other copies are in #4475's census.
