# 2026-11-29: #3751 (pcl) a fifth precompiled header, the maths headers and Placeable.h, for IplStore; pchz, Rect.h and QuadTree don't land

**Asked (maintainer, cpo8's census rows, #3751 [7261370826](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7261370826)):**
measure the precompiled-header rows game-wide and land what meets the standing approval: measured better, `.bss`
unchanged, count windows intact. The rows are:
- (b) pchz: weather.h and CutsceneMgr.h last, for Events, pickups, Heli, World and script6;
- (c) Rect.h: QuadTree, 841 bytes;
- (d) what else the maths header held: IplStore and Collision, 2,265 bytes.

(a), the 4th header, is #4403.

**Answer:**
- **(d) IplStore: a fifth precompiled header, the maths headers plus Placeable.h, for IplStore.cpp alone.** On main
  4f1902a2c the LINK 7 image goes from 14,667 / 13,236 to **12,494 / 11,063** (-2,173, compact and patched). Copies stay
  at 142, own at 0, the build `matches` and bssdump finds 0 of 473 objects different. It's a **draft**: the standing
  approval covers a 4th header and the maths header's contents, not a 5th header.
- **Placeable.h can't go in the maths header itself.** With it there (195915a32 + 3a84264a8), IplStore gains as much,
  but Collision goes 1 → 4 copies (+578 bytes) and TimeCycle 0 → 1 (+4,751). In that build (with CutsceneMgr.h last too) the net was +3,291 bytes and +5 copies. So
  IplStore's original `.pch` held Placeable.h and Collision's and TimeCycle's didn't.
- **(b) pchz: not landed, because copies rise.** Measured on 195915a32 (173 copies, 23,258 / 21,835):

  | precompiled.h change | copies | image compact / patched |
  |-|-|-|
  | CutsceneMgr.h and weather.h last | 174 (entryexits -1, script7 +1, weather +1) | 22,552 / 21,567 |
  | weather.h last | 174 (weather +1) | 23,053 / 21,630 |
  | CutsceneMgr.h last (in one build with the maths change above) | script7 +1 | not separated |

  None of them reaches pickups, script6, World, Events or Heli. That agrees with ilw's floors (#3751, 20:10Z): those
  copies need about 30-200 KB more `.pch` IL ahead of them, and no reorder of the list gives that.
- **(c) Rect.h and QuadTree: no list form.**

  | change | QuadTree copies | own | QuadTree bytes |
  |-|-|-|-|
  | main | 5 | 0 | 828 |
  | QuadTree.cpp under the maths `.pch` | 0 | **2** (InSector, ForAllMatching) | +346 |
  | the same, with Rect.h in the maths header | 5 | 0 | same as main |
  | Rect.h right after AnimManager.h in precompiled.h | 5 | 0 | entryexits -1, but CustomCarEnvMapPipeline +2 and weather +1 |

  Rect.h comes in through entryexits.h, so it can't move later than it is. Under the empty `.pch`, pcho's result was
  the same as the maths one: the copies go in place, but two own functions go out.

## Done

- **src/Game/precompiled_placeable.h**: precompiled_maths.h's four includes, then Core/Placeable.h.
- **tools/build.py**:
  - `PLACEABLE_PCH_HEADER` and `PLACEABLE_PCH_UNITS` (IplStore.cpp, out of `MATHS_PCH_UNITS`);
  - a branch in `second_pch_header`, the mechanism of #4346, #4363 and #4403;
  - #4403's `empty_pch_digest` already keys the header by what Placeable.h reaches.
- **tools/gen-ide.py**: the fifth header in `SECOND_PCHS`, and ide/ regenerated.

IplStore.obj's run (404190-4043c0) is now the original's apart from two adjacent swaps. CSimpleTransform::GetTranslate
(404380) comes after CMatrix::GetTranslate (404390), and CPlaceable::GetPosition (4043a0) after
GetLodDistanceUnscaled (4043b0). Each is one 16-byte slot off, so seq2 still counts them, but the object's bytes go
from 2,074 to 36. Before, both copies were 100-plus records late (GetPosition was the unit's 198th record).

res3's IplStore lead (player.h moved up, #3751 19:52Z) is IL-only. This header takes the same two copies without
touching IplStore.cpp.

## Learned

- When seq2's copy count and the image disagree, believe the image. Here the same two copies count as "out" before
  and after, but they went from 100-plus records late to one slot off.
- One header can't hold both IplStore's and Collision's `.pch`. Their copies want different contents, so the
  original's maths-like `.pch` wasn't a single file for all of them, or not the same in every unit.
