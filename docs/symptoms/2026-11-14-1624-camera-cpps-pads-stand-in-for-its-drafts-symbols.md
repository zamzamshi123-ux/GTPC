# Camera.cpp's three pads stand in for its drafts' symbols

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** with `HandShakerPadN`, `CameraPadN` and `ArrestPadN` all taken out (main at 8a2129a77), the matching build
gets `Process_DW_CamManCam` (51b120) and `ProcessArrestCamOne` (518500) right and only `Process_DW_HeliChaseCam` (51a740)
wrong (gHCM at 47 mod 64). Compiled with `/DNONMATCHING` (`try-func.py src/Game/Core/Camera.cpp --flags /DNONMATCHING`),
which adds the headers' draft-only declarations and the four Camera drafts' bodies (CamControl's above all), all three
match with no pad at all (gHCM at 12, gHandShaker at 55, BUSTED at 33, TheText at 21). With the pads in, that compile
gets HeliChaseCam and CamManCam wrong. In the matching build, one pad of N declarations just ahead of
`class CHeliCamSettings;`, with the other two gone, matches all three at N = 17-19 and 24-36 (30: 6 up, 6 down).

So what the pads make up for is, at least in part, what the drafts declare: the original had those bodies and
declarations. Defining gHCM where Android does (just ahead of HeliChaseCam) didn't match in either compile, but our
order of functions is far from Android's there (Android has CamControl, CCam::Process and Process_FollowPed_SA ahead of
it), so that isn't a test of Android's layout.

**Try:** when a pad's function matches under `/DNONMATCHING` with no pad, the pad is waiting for drafts: say so by it,
and expect it to go as they match. To shrink Camera.cpp's three pads to one, use the N above.
