# 2026-11-22: #3750 (ord3) definitions in the original's emission order in 9 more files, and what holds the rest back

**Done:** `reorder.py --dry-run` over the 142 files still out of order on 878f4f3b0 (every one but PlayerPed.cpp and
TaskAttack.cpp, which inl4 has for #3751), smallest first, and `--rounds 2` on Vehicle.cpp, Camera.cpp,
VehicleModelInfo.cpp, Shadows.cpp and entryexits.cpp. Nine files came out better and their orders are in: Camera.cpp
71 to 68 (no guard renamed, and every count-fragile function of the unit kept its bytes), TaskEmergencyServices.cpp 4 to
1, pickups.cpp 12 to 10, train.cpp 4 to 2, TaskGoTo.cpp 14 to 12, Ped.cpp 22 to 21, TaskCollisionResponse.cpp 22 to 21,
AEAudioHardwarePC.cpp 5 to 4 and CustomBuildingDNPipeline.cpp 1 to 0. Only whole definitions moved, no byte changed and
every gate passed. The before and after counts of `link7.py --compare` are in the pull request.

**Learned:** the "header inline" that holds most of the rest back is the precompiled header's. cl 13 compiles an inline
of the precompiled header only after all of the unit's own functions, and any function that calls one, directly or
through an inline of the unit's own headers, waits for it. An inline the unit reads outside the precompiled header is
ready at once ([symptom](../symptoms/2026-11-22-2046-cl-13-compiles-the-precompiled-headers-inlines-at-the-end-of-the-unit-and-their-users-wait-for-them.md)).
So no definition order or include order of the unit can put such a function in place. Only the precompiled header's
contents can, and the original's credits.cpp, built with `/Yu`, has Start ahead of Stop, which says
`CTimer::GetTimeInMilliseconds` wasn't one of its precompiled inlines, while ours has Timer.h in it from the `.bss`
evidence. With an empty precompiled header, 35 units come out exactly in the original's order and 65 come out better,
but 54 come out worse with the orders chosen under the real one, so the header list isn't settled by that count.
Leaving Timer.h out of the real list gives 9 units better and 2 worse (827 to 818). Precompiling only the eight headers
that don't reach Maths.h gives 1001, so Maths.h's, Vector.h's and matrix.h's inlines did wait in the original's units.

**What's left** (879 functions in 148 objects on this branch):
- *Waiting for a precompiled inline* (most): credits.cpp's Start (Timer.h), restart.cpp's CRestart::Initialise
  (`CVector(float, float, float)`, Vector.h), script3.cpp's ProcessCommands600To699 (CPlaceable::SetOrientation, which
  calls matrix.h's), Lines.cpp's RenderLineWithClipping, the AnimBlend*.cpp files (Quaternion.h, CompressedFloat.h,
  AnimBlendSequence.h). The 35 units listed in the symptom are this alone.
- *RenderWare's VC6 files* (52 functions in 7 files, no precompiled header): in batextur.c, palquant.c and baclump.c a
  callee moved above its caller changes the caller's code, so try-func rejects the order (ord's finding);
  bageomet.c, baimage.c, effectPipesD3D9.c and skind3d9generic.c had no better order that try-func accepts.
- *The model mispredicts:* VehicleModelInfo.cpp (5; ord2's order came out at 14) and Vehicle.cpp (63, the refitted
  model's best compiles to the same 63).
- *No better order the compile accepts:* Shadows.cpp and entryexits.cpp (1 each), even with `--rounds 2`.
- *Count-fragile:* Camera.cpp went in at 68 with every fragile function matching; no other fragile unit had an order
  that helps.

**Next:** settle the precompiled header's list by the order evidence: `reorder.py --dry-run` under `GTASA_PCH_FILE`
with candidate lists, one header out at a time as Timer.h was, so that each unit gets its best order under each list.
Then weigh the result against the `.bss` evidence of 2026-11-20-0421. A change to the list re-pays the
count-fragile functions, so it's a decision for the maintainer.
