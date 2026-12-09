# Camera.cpp's windows after the inline IsSphereVisible: text.h at Android's neighbour, gHandShaker moved up

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.

Family: locals

**Symptom:** on main after #2088 and #2098, the three-argument `CCamera::IsSphereVisible` as a Camera.h inline
(docs/symptoms/2026-11-12-1651) adds 11 symbols ahead of everything in Camera.cpp. `Process_DW_CamManCam` (51b120) then
differs by 113 bytes: `gHandShaker` goes from bucket 61 to 8, outside its 21-63 window (symptom 2026-11-12-1240). With
text.h after PostEffects.h, as in #2063, `ProcessArrestCamOne` (518500) differs too (TheText 1, the `BUSTED` string 32).

**Seen:** measured with `void zzPadN();` lines ahead of `#include "Camera.h"` (moving every symbol by N) and
`try-func.py` against a matching build of main.
- text.h right after messages.h, Android's neighbour: TheText 14, string 32. ProcessArrestCamOne matches from 7 fewer
  to 30 more symbols; -8 (TheText 6, string 24) and +31 (TheText 45, string 63) break. This agrees with
  2026-11-12-1920: TheText breaks at 6, the string at 63.
- The `CHandShaker` block (class, `extern`, then `CEntity::GetBoundRadius` as #2088 has it) ahead of
  `CCamera::ProcessFOVLerp(float)`: gHandShaker is 93546, bucket 42. CamManCam matches from 21 fewer to 21 more; -22 and +22
  break. Other places: right after the includes (Android's, gHandShaker 9), ahead of ProcessVectorMoveLinear(float) (36),
  where main has it (8).
- So the unit takes 21 more header symbols (CamManCam) and 7 fewer (ProcessArrestCamOne). Every other Camera.cpp function
  compares as on main.
- train.cpp's `CTrain::AddNearbyPedAsRandomPassenger` (6f8170) swaps two pairs of stack slots ([esp+2Ch]/[esp+34h] and
  [esp+5Ch]/[esp+7Ch]) at exactly this count: 1, 2, 3 and 50-63 declarations at train.cpp's #1204 pad spot all match.
  CreateMissionTrain still matches with one there.

**Try:** when a header ahead of Camera.cpp grows past 21 symbols, move the CHandShaker block up again (each small CCamera
function ahead of it is about 6 symbols) rather than adding pads; when text.h's window breaks, recheck it with the sweep
above before moving text.h away from messages.h.
