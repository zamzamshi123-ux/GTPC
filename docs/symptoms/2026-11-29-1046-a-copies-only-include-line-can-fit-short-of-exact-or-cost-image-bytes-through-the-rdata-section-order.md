# A copies-only include line can fit short of exact, or cost image bytes through the `.rdata` section order

Family: calls

**Symptom:** [pred4's search](2026-11-29-1046-libclang-tags-each-il-body-with-its-include-piece-so-the-predictor-searches-include-moves-and-finds-8-copies-only-ones-in-25234.md)
or a hand reading of the original's copy run gives an include line that passes the copies-only test, the moved
header's own copies landing between their neighbours'. A scratch compile confirms the copies go in place. But the
count of copies out of place doesn't drop by as many, or LINK 7's image grows.

**Try:** measure the object's image bytes as well as its copies, and say what the line can't fix. wp4b (#3751
[7253029182](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7253029182), #4369; zsrv's scratch
`fm/wp4b`, run.sh's full gates serially) took pred4's three WP4 leads:

- **Exact: carai's TaskPolice.h** (src/Game/Control/carai.cpp:23-26, between PedIntelligence.h and VehicleModelInfo.h).
  The original has CPedIntelligence's copies at 41be90-41bee0, TaskPolice.h's one copy,
  CTaskComplexCopInCar::SetArrivedAtDestination, at 41bef0, and CVehicleModelInfo::GetVehicleList at 41bf00. carai.obj
  out 4 → 3, its image bytes 171 → 94.
- **Short of exact: carctrl's ColModel.h** (src/Game/Control/carctrl.cpp:4-8). The original's run is CMatrix::GetUp
  (420880), CBoundingBox::GetBoundBoxMin and GetBoundBoxMax (420890, 4208a0; src/Game/Collision/ColModel.h:34-35),
  CPlayerInfo::GetLastTargetVehicle (4208b0), then pathfind.h's run from 4208c0. So ColModel.h's copies come ahead of
  player.h's. But player.h has to stay the first line (carctrl.cpp:1-3, #1328: FindPlayerCoors's symbol number for
  GetAIHeliToAttackPlayer), so ColModel.h goes right after it. The two ColModel.h copies go in place and
  GetLastTargetVehicle becomes the one out: net -1, carctrl.obj out 6 → 5, image 1,261 → 1,251. The comment at the line
  says so.
- **Dropped: taskallocator's PedGroup.h first** (src/Game/Task/TaskAllocator/taskallocator.cpp:1 is TaskBasic.h now).
  It puts CPedGroupIntelligence::GetPedGroup (69bb30, PedGroup.h) in place, taskallocator.obj out 2 → 1, but the image
  grows by **13** bytes: the object +4, KERNEL32 references +9, `.rdata` +2. objcmp shows taskallocator.obj's `.rdata`
  sections come out in another order, as literals and vtables follow their first user's copy
  ([the `.rdata` file](2026-11-29-0217-an-rdata-object-off-its-address-is-usually-copies-out-of-order-as-literals-and-vtables-follow-their-first-users-copy-and-link-7s-rdata-bytes-in-place-hide-a-swap-of-pointers.md)).
  WP4 measured the same +13 (#3751 7249447345). `.bss` is unchanged. The move was taken out.

What landed (#4369, both untagged with a layout comment): image 42,014 → 41,919 on main with #4368, seq3 167 → 165,
`.text` in place 0x422e80 → 0x422ec2, own 4 = 4; try-func `--all` 0 failed, cwprobe `--full` all 0 with all 26 maps
the same as main's, count-windows `--shifts -32:31` unchanged on carai and carctrl (41da30 and 42f3c0 full, 430050
-4..+6). pred4's fourth lead, carctrl's Debug.h ahead of player.h, was a predictor miss (scratch 6 → 6).
