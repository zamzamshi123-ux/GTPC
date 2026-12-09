# 2026-12-03: AEWaterCannonAudioEntity, fluff and WeaponInfo on the one precompiled header, and a sweep of every unit (#4885, pch1)

**Done:** AEWaterCannonAudioEntity.cpp compiles with precompiled.h again, so the no-PCH exception list goes from 15
units to 14. It was listed in 2026-11 because CAESound::SetEnvironment held its caller (pch6). On today's
precompiled.h its copies and functions come out in the original's order, with the same bytes and `.bss` (build.py
`matches`).

fluff.cpp and WeaponInfo.cpp leave the empty header. Each has one include line moved, found by the search below, and
the original's layout is the evidence for it, so it's untagged with a comment:
- fluff.cpp reads Entity.h first, where Android has it after Clock.h. That puts CEscalator()'s copy at 717110.
- WeaponInfo.cpp reads Entity.h ahead of WeaponInfo.h. That puts CWeaponInfo()'s copy at 743c30.

**Sweep.** Scratch `kit/order.py` compiles one unit (uncached, about 1 s) and checks that the `.text` COMDATs LINK takes
from its object are in the map's order, which is the original's since the exe matches. On origin/main 69d10b12d, with
every one of the 61 units still off precompiled.h moved onto it and nothing else changed:
- Two units are in order: AEWaterCannonAudioEntity, and PC_PlantsMgr_overlay. PC_PlantsMgr_overlay is in order, but
  its bytes change (5dd1e0-5dd910, plus CGame::InitialiseEssentialsAfterRW), so it stays on the list.
- The other 59 units are 1-18 out of order: 31 have 1, 13 have 2, and carctrl has 18, streaming 15, IplStore and
  AnimBlendAssociation 13 each.

**Include-order search.** Scratch `kit/search.py` tries single moves of a unit's top-level include lines.
- TaskAttack, every line to every slot: one move gives 0, AudioEngine.h first. But it changes the static initialisers
  at 851f30-851fd0, as inc2 found in 2026-11, so it's out.
- `--fast` (each line to the first slot or after the last) over the 41 units with 1 or 2 out:
  - fluff and WeaponInfo reach 0 (above). In fluff, fluff.h last, or any of Entity.h, Physical.h, BaseModelInfo.h,
    ModelInfo.h, CutsceneObject.h or Object.h first, gives 0. In WeaponInfo, WeaponInfo.h last, or Entity.h or
    Camera.h ahead of it, gives 0.
  - pickups goes from 2 to 1 (Pad.h, AudioEngine.h or PedIntelligence.h first).
  - None of the other 38 improves.

**Learned:** what keeps most of these units off the one header is IL, not include order. AnimBlendHierarchy is an
example:
- The original has CAnimBlendSequence's precompiled GetKeyFrame, GetCompressedKeyFrame and
  DecompressKeyframeTimeFloat (`.pch` about 0x7000) ahead of its first own function (4cf1f0-4cf250).
- So its unit had more own IL than that ahead of its functions, where ours has about 0x200.
- Pad.h first (12.7 KB of IL) changes nothing: it's still 7 out.
- Any of TaskAnims.h, TaskCar.h, Route.h, TaskGoTo.h, TaskInterior.h or TaskPolice.h (about 25-60 KB of IL each, none
  reaching Camera.h or handlingMgr.h) at any include slot gives 0 out in a one-unit compile. Scratch `kit/hsize.py`
  lists the IL of all 326 headers that don't reach those two.

So the units left can mostly sit on the one header only with IL-only includes, the FAKEMATCH form #4331 and #4415
already use, each needing a full build for bytes, `.bss` and count windows. That would be dozens of invented include
lines, against 14 extra headers and the no-PCH list. It's a trade for the user to rule on (#4885).

**Gates** (on origin/main 69d10b12d): in the PR.
