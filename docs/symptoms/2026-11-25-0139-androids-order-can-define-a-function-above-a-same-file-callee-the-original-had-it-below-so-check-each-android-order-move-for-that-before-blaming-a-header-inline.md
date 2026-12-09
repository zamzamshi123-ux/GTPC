# Android's order can define a function above a same-file callee the original had it below, so check each Android-order move for that before blaming a header inline

Family: order

**Symptom:** after putting a unit's definitions in Android's order, a function that was in place comes out a pass
late, with every caller of it. Its own calls look fine, so the wait gets blamed on a header inline or a static. After
ordc's #4112 (Camera.cpp in Android's order), `CCam::Process_FollowPed_SA` (522d40) was held one pass longer than in
the original and came out after `Process_FollowCar_SA`, so their 36 `.data` statics traded places
([11-25-0016](2026-11-25-0016-score-a-units-function-local-statics-against-config-datas-original-addresses-as-mains-own-can-be-out-of-order-and-link7s-data-bytes-in-place-can-fall-while-the-order-improves.md)).
ordr (#4113) traced a chain from it to `CIdleCam::GetLookAtPositionOnTarget` (50eae0) and suspected its
function-local `femalePartsOffset`, the first displaced `.data` byte (8ccc8c). That wasn't it.

**Why** (aud57, #4115, #3750): FollowPed_SA calls `gIdleCam.Process()` (Camera.cpp:11236). Android's Camera.cpp
defines `CIdleCam::Process` (Android's line 2073) above the `CIdleCam::Run` it calls (Android's 2213), and #4112 took
that order: Process was at Camera.cpp:8347 and Run at 8380 (at cb01368eb). A function defined above a same-file
callee waits for it
([11-21-2244](2026-11-21-2244-cl-13-emits-a-function-after-the-files-others-when-it-waits-for-a-callee-or-an-inline.md)),
so Process waited a pass and FollowPed_SA waited with it. The original has Process at 522c80, between
Process_AimWeapon (521500) and FollowPed_SA, far below Run (51d3e0), so it wasn't above its callee there. #4115 defines Process after
`Process_AimWeapon`, where its address is and where it was before #4112 (now Camera.cpp:10667, below Run at 8350).
With `femalePartsOffset` left where it was, 8ccc8c is at its address.

So "the original's file is Android's order"
([11-24-1400](2026-11-24-1400-the-original-defined-its-files-in-androids-order-and-its-held-functions-come-out-in-passes-over-that-order.md))
doesn't hold for every function: Android's file can have moved a member above the helper it calls.

**Measured** (aud57's candidates, each `try-func.py` 0 failed, all below Process_DW_BirdyCam (51b850), the last
count-fragile function, so no window and no static guard number moved):

| candidate | out of place | statics out of order (`.data` + `.bss`) | at the original's address (`.data` of 164, `.bss` of 89) |
|---|---|---|---|
| #4112 (main) | 20 | 37 + 16 | 35, 38 |
| A: Process after Process_AimWeapon | 19 | 23 + 16 | 64, 38 |
| C: A, and TryToStartNewCamMode after IsItTimeForNewcam | 18 | 23 + 17 | 64, 33 (`ProcessObbeCinemaCameraCar` held) |
| E: C, and LookLeft after CCam::Process | 17 | 23 + 17 | 64, 33 |
| G: E, and ProcessObbeCinemaCameraCar after Process_Cam_TwoPlayer | 16 | 22 + 16 | 69, 38 |

G landed: Camera.cpp 20 to 16, and `link7.py --compare` 202 to 198 of 11810. `.data` at the original's address went
to 69, better than the 64 before #4112, and link7's `.data` bytes in place to 0x3f892 (0x3f82a after #4112). ordc's
neighbour search seeded from G found nothing better. The 16 left are the held block from `CCamera::ProcessShake` to
`Process_DW_PlaneCam3`, which the original emits ahead of CalculateDerivedValues to CameraColDetAndReact. It runs
across the count-fragile functions, and ordc found that freeing it breaks 518500, 51a740 and 51b850.

**Try:** when a function comes out later than it should after a move to Android's order, list what it calls in its
own file and where each callee is defined, and follow the chain up its callers. A member above its own helper (Process
above Run) is the first thing to check, before header inlines or statics. Then put the function where its address is
and score the result on all three of the measures above. Rank orders by the statics out of order (count less the
longest run in address order), which counts what still has to move. The exact address is the finish line, since LINK
7.0 needs every static at its address (#3736), but it's a prefix measure: one block out of place shifts everything
after it until the sizes line up again. G was the only candidate better on all three. aud57's kit is in
`~/.cache/gtasa-pc/fm/aud57/kit/` (`statord.py`, `ev.sh`).
