# A precompiled-header change reopens the holds it moves, so re-read the units whose gaps it crossed and their backed orders

Family: calls

**Symptom:** after a change to src/Game/precompiled.h, an order chosen earlier to steer a hold is now the wrong one, or
a backed order that failed before now works. gng's #4332 moved Streaming.h from after TxdStore.h to after entryexits.h
(now src/Game/precompiled.h:55-56;
[gng's journal](../journal/2026-11-28-1610-gng-streaming-h-after-entryexits-h-with-gangs-cpp-and-clothesbuilder-cpp-ped-h-as-fakematch.md)).
cen9 found it also moved every `.pch` body between the two places about 3.99 KB earlier (#3750
[7242828193](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7242828193)): `CRect(float, float,
float, float)` from 0xb775 to 0xa7e4 on the /O2 `.pch` 050705fc0f440dfa, and GetHashKey by -3,999. Rect.h now comes
into the `.pch` through entryexits.h. Gaps that crossed zero, or came near it:

| held body | gap before → after #4332 |
|-|-|
| AnimManager's GetAnimation(uint32), on GetHashKey | 2,216 → **-1,783** (not held any more) |
| loadingscreen's RenderSplash, on `CRect(MMMM)` | 4,397 → **412** |
| font's PrintChar | 14,989 → 11,004 |
| QuadTree's InSector | 44,649 → 40,664 |

**Try:** re-read every unit whose gap the change crossed, and in each of them the orders chosen against the old
`.pch`. own19 landed two from cen9's list as #4338 (#3750 [7243603037](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7243603037)):

- **AnimManager.cpp** (src/Game/Animation/AnimManager.cpp:128-137): GetAnimation(const char\*) ahead of
  GetAnimation(uint32), libGTASA's order (its :196 and :218, and :196 inlines :218 at call line 198), and Android's
  (:116, :121). The maintainer's ord8 (#4122, 2026-11-25) had put the uint32 one first, while it waited on GetHashKey's
  precompiled body. Now it doesn't (with the const char\* one ahead of it, its key is at `ex` 0x7fec and GetHashKey's
  body at 0x786e, a gap of -1,918), and the const char\* one calls it ahead of its definition, so it's held, to the
  original's 4d42f0. That reverts #4122's order, citing it in the comment. AnimManager.obj 13 → 11 copies out, own
  -1, and the pair #4332 had reversed (RemoveFromUncompressedCache / GetAnimation) is back in order.
- **loadingscreen.cpp** (src/Game/FrontEnd/loadingscreen.cpp:64-68): NewChunkLoaded between Shutdown and RenderSplash,
  libGTASA's order (:202 < :324 < :371) and Android's (:63 < :99 < :115). Its 578 bytes of IL take RenderSplash's key
  from 0xa648 to 0xa88a, past `CRect(MMMM)`'s 0xa7e4 by 166, so RenderSplash comes out in the first pass, after
  Shutdown (58ff60). NewChunkLoaded calls GetClockTime, DoPCScreenChange and DisplayPCScreen ahead of their
  definitions, so it's held to the end, the original's 590d00. Own 2 → 0 (the original's loadingscreen.obj has no
  copies). Before #4332 the same move would have been 3,819 bytes short. It's a definition order from libGTASA's DWARF that moves a hold, which is backed
  ([11-28-0933](2026-11-28-0933-a-same-bytes-form-that-only-moves-a-hold-is-a-steering-choice-not-the-case-where-pcs-bytes-accept-only-one-form.md)),
  and there's no include line in it, so #4331 doesn't come into it.

#4338: own 13 → 10, seq3 263 → 259, strict byte-exact +72, LINK 7 image -3,956 bytes, every 64-shift map the same.
The margin is only 166 bytes: a precompiled-header change that puts more than 166 bytes of bodies ahead of
`CRect(MMMM)` holds RenderSplash again. That's a bound for WP1's levers. wp1 then swept Rect.h through the list on
5770cbfca, where only loadingscreen's two gained, and re-tried its best places on 5e7022f14, after #4338: own stays
at main's 8 by its per-unit count and copies go 322 → 322-324, so Rect.h earlier has nothing left to buy. No place
of sprite2d.h puts Sprite's AddTrilistIndices in order either
([wp1's journal](../journal/2026-11-28-1925-wp1-the-precompiled-headers-bounds-no-list-move-and-the-second-pch-built-and-measured-for-a-ruling.md), #4341).

**Then check that nothing else moved.** rch re-checked the rest on main e6ddd3028 and found nothing more (#3750
[7243859666](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7243859666); kit in zsrv's scratch
`fm/rch/kit/`):

- **An IL scan of all 354 `/Yu` units** for own bodies reaching a `.pch` body in the range #4332 moved
  ([0x65a0, 0xb7fb)). The model frees AnimManager's 4, CustomCarEnvMapPipeline's CustomPipeMaterialSetup and
  AtomicSetup, and font's GetNumberLines, ProcessStringToDisplay and ProcessCurrentString, all at the original's
  address but AnimManager's pair. Still held and out of place: QuadTree's InSector (-40,664), font's PrintChar
  (-11,004), RenderSplash (-412, fixed since by #4338), and AnimManager's UncompressAnimation and
  RemoveFromUncompressedCache (-1,402, -637).
- **The 33 IL-steering include moves** of ord4, ord5, ord6 and ordf (#4066, #4075, #4082, #4108), each put back after
  its neighbour from before the PR: 19 worse, 14 the same, 0 better. One is dead: TaskGoTo.cpp's ColSphere.h
  (src/Game/Task/TaskGoTo.cpp:3, #4066) is now a repeat, as TaskBasic.h and Pad.h ahead of it bring ColSphere.h in,
  and deleting it gives an identical object. That's a cleanup lead, not worth a PR alone.
- **Camera.h's data block** (cen9's lead C) still reverses streaming.obj's CCamera::GetMatrix and `CVector::operator+=`
  (the original's 406d70 < 406dc0). Moving the block after the methods takes 657 bytes of IL from ahead of GetMatrix,
  whose key goes from 0x3eee to 0x3c5d, 382 bytes short of `operator+=` at 0x3ddb. Vector.h is ahead of TxdStore.h, so
  #4332 didn't move it, and no backed line gives streaming 382 bytes more.

**The copies left go the other way.** Of the moved headers' copies still out of place, every one comes out too
**early** in ours: CutsceneMgr.h's six, weather.h's two, AnimManager's GetAnimBlendAssoc, specialfx's
TriggerCameraFlash and Camera's GetLodDistanceScale and UsesLodMultiplier. rch reads that as the opposite direction to
#4332's shift, so they're input for WP1: a bound against moving that block earlier still, not rows it would fix.
