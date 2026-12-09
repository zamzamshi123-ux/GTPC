# 2026-11-08: Planes.cpp part 2

**Done:** #279's four free functions and another look at #888's FindPlaneCreationCoors draft.
`CPlane::ProcessControlInputs` (6cadd0) and `ProcessFlyingCarStuff` (6cb7c0) match from source; `PreRender` (6c94a0) and
`DoPlaneGenerationAndRemoval` (6cd2f0) are drafts; FindPlaneCreationCoors is unchanged (its one deferred `add esp, 8`).

**Learned:**

- PC's ProcessControlInputs is mostly its own (mouse flying, look keys, gear on the right shock button); see the
  symptom file. A local for the steer multiplier is the one workaround (FAKEMATCH #1111).
- DoPlaneGenerationAndRemoval calls `SetPosition`, `SetMatrixForOrientation` (sub_6c4130), `SetMoveSpeed`, `SetEngineOn`
  and `GetWantedLevel` out of line, and cl does the same with the inline headers as they are. Its frame matched once
  only `TargetCoors`, `PlaneOrientation` and `FlightHeight` were shared by the heli and plane branches, with a `Coors`
  in each. What's left is that the original treats its address-taken locals as not aliased by stores through the new
  vehicle.
- PreRender's two-pass propeller loop is `cmp edi, 0Ch` in the original: only an explicit `if (nCompStatic !=
  PLANE_STATIC_PROP) break;` gives it. cl orders a flat four-term sum the same whatever the source order.

**Decided:** `modelID` renamed to `_ZN6CPlane19GenPlane_ModelIndexE` (bss and the one asm that uses it). Plane frame
ids added to HierarchyIds.h (after the car's enum) and the `ROT_AXIS_*` enum to Vehicle.h, both from Android.

**Next:** the two drafts' remaining differences (in their comments), and FindPlaneCreationCoors.
