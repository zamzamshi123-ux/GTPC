# 2026-11-30: streaming.cpp's Pools.h line ahead of EmptyStreamingFunction1 (#4475)

**Done:** streaming.obj's CStreaming::RequestAnimations copy (407120) is in place. Under streaming.cpp's own
precompiled header (#4610) Streaming.h's precompiled CStreamingInfo copies come ahead of RequestTxd's, as the
original's, but RequestAnimations' came after EmptyStreamingFunction1 (407140) and CGeneral's: a precompiled copy comes
out where the unit's own IL passes its offset in the `.pch` (docs/symptoms/2026-11-25-1428-*), and between RequestTxd
and the stub the unit had no IL. Pools.h's include line, from the headers with no copy in the run, now sits there: its
IL takes the unit past RequestAnimations' offset, so the copy comes ahead of the stub (include order fitted to the
original's layout, with a comment).

Each of streaming.cpp's include lines was tried there (one-unit compiles scored as seq2 scores the object). Pad.h,
carctrl.h, pathfind.h, AtomicModelInfo.h, Object.h and CutsceneObject.h do the same; Pools.h is the one the unit uses
most. With it, a round moving 14 of the tenth header's headers to every place finds nothing below 12, nor does any
include line moved ahead of Entity.h's (for CAnimManager::GetAnimationBlock).

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too) |
| copies out of order (seq2) | 49 in 18 objects | **48** in 18 (streaming 13 -> 12) |
| own functions out of place | 0 | 0 |
| LINK 7 image (`--link-only --link7`) | 5,194 bytes differ | **4,277** (-917) |
| `.bss` (bssdump) | | 0 of 473 objects differ |

`count-windows.py --shifts -2:2 --check config/count-windows.csv` passes. The image drops most because the run's
copies after 407120 (the stub, zones.h's, CGeneral's, ClumpModelInfo.h's...) are now at the original's addresses.

**Measured, not landed:** naming tag.cpp's stub (49cc10) `CTagManager::CreateTagPipeline`, as libGTASA's DWARF
declares one (tag.h, private, after FindTagDesc), costs every reader of tag.h one symbol (tag.h is precompiled):
AEPoliceScanner 4e6f60 stops matching and PedGroup 5f8180 narrows to -2..+0 (`count-windows.py --shifts -2:2`). It
needs a backed declaration taken out of a precompiled header to pay it, so it stays EmptyTagFunction.
