# 2026-12-03: Thirteen units on the one precompiled header with IL-only includes (#4885, pch1)

**Done:** 13 units now compile with precompiled.h. Each reads one large header first, only for its IL, tagged
`FAKEMATCH (#4918)`, under the end game's standing approval (1).
- **9 come off the no-PCH list** (14 → 5): AnimBlendHierarchy, AnimBlendSequence and RpAnimBlendClump;
  AEFrontendAudioEntity and AETwinLoopSoundManager; Matrix, Quaternion, CustomBuildingPipeline and
  VehicleAnimGroupData.
- **4 more**: ColModel and font (off the empty header), Timer (off the handy header) and CustomBuildingDNPipeline.
  CustomBuildingDNPipeline was precompiled_pipes.h's only unit, so that header goes, with its creator and project
  entries.

| unit | pad |
|-|-|
| AnimBlendHierarchy, AnimBlendSequence, ColModel | Route.h |
| CustomBuildingDNPipeline | TaskAnims.h |
| the other nine | AEUserRadioTrackManager.h |

**Why it works:** each of these units' functions inlines precompiled inlines whose `.pch` offsets lie past the
function's own IL offset, so cl 13 holds it to the end of the unit (docs/symptoms/2026-11-25-1428-*). The original has
them in definition order, with the precompiled copies ahead of them: AnimBlendHierarchy.obj starts with
CAnimBlendSequence's GetKeyFrame, GetCompressedKeyFrame and DecompressKeyframeTimeFloat (4cf1f0-4cf250, `.pch` about
0x7000) where ours has about 0x200 of IL ahead of its first function. The original's unit parsed that much more IL of
its own. Which header gave it isn't known, so each pad is tagged.
- Each pad is one of the headers that don't reach Camera.h or handlingMgr.h, whose constants' dynamic initialisers
  would join the object. Scratch `kit/hsize.py` lists all 326 of them with their IL.
- Each was found by a one-unit search (`kit/search.py UNIT --fast PADS...`, the pad on the unit's first line) and
  checked by a full build.
- The NO_PCH units were listed because precompiled.h held their functions (pch5, pch6). The pad gives them the IL to
  wait less, which pch6 found nothing backed to give.

**Not taken:**
- cutscenecamera.cpp and Radar.cpp reach 0 with a pad in a one-unit compile, but the full build differs:
  cutscenecamera's DeleteCutSceneCamDataMemory at 5b24a0, and Radar's `_$E` initialisers (84efe0-84f080) and `.rdata`.
- 14 units only improve with one pad: AnimBlendAssocGroup 6 → 1, AnimBlendAssociation 13 → 3, AnimBlendNode 3 → 1,
  AnimBlendUpdate 4 → 1, AnimManager 10 → 4, IplStore 13 → 12, carctrl 18 → 6, pickups 2 → 1, script12 5 → 4,
  Physical 4 → 1, CarFXRenderer 4 → 1, Sprite 2 → 1, entryexits 7 → 4, Collision 4 → 2.
- 33 don't improve with any pad: the units whose copies have to come later than the `.pch` puts them (the tlate,
  mtimer, short, vtimer, mfirst and streaming headers' units, script, TaskAttack and the rest). More IL can't move a copy
  later, and include order didn't either (the 2026-12-03-1358 entry). Those need what the original's headers differed by.

**Gates** (on origin/main bbcce773c): in the PR.
