# Camera.cpp's three pins measured jointly: the "BUSTED" string has a window of its own

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.

Family: locals

**Symptom:** one more header symbol ahead of Camera.cpp (`CPad::ResetAverageWeapon`'s declaration out of its `#ifdef`,
#2195) and `CCam::ProcessArrestCamOne` (518500) swaps its two loads again (5 bytes in try-func, 9 in the linked exe),
though `TheText` was at 28, in the middle of its window. The other symbol it follows, the `BUSTED` string literal, was
at 0: each Camera.cpp draft accepted since 2026-11-13-0054 had moved it (it counts every declaration ahead of the
function in the file), and nothing watched it.

**Seen:** on main 506d97abc, with `tools/il-dump.py src/Game/Core/Camera.cpp --grep 'TheText|BUSTED|gHCM|gHandShaker'`
for the numbers and `try-func.py` against a matching build for each count.
- The string alone (N `struct` declarations after gHCM's `extern`, TheText held at 28): matches at 0 and 7-62, breaks at
  1-6 and 63.
- gHCM alone (its own pad count, 0-26): `Process_DW_HeliChaseCam` (51a740) matches at 1, 2 and 7-19 and breaks at 3-6
  and 20-27; in the joint sweep it also matches at 0 and 30-37 and breaks at 38-63.
- Everything together (N declarations ahead of `#include "Camera.h"`, 0-63, which is also 1-64 fewer): with the layout
  below, ProcessArrestCamOne matches from 7 fewer to 34 more (TheText 63 breaks; at 8 fewer TheText is 20 and the string
  8, which breaks though the string's 8 is fine with TheText at 28, so the two aren't independent), HeliChaseCam from 3
  fewer to 9 more, `Process_DW_CamManCam` (51b120) from 23 fewer to 19 more (gHandShaker 21-63).

**Try:** what each placement moves: a declaration ahead of the includes moves all four numbers; gHandShaker's block
moved ahead of a small CCamera function moves only gHandShaker (6 per function); the `CameraPadN` lines ahead of
gHCM's `extern` move gHCM and the string; declarations after gHCM's `extern` move only the string. The layout since
this file: the CHandShaker block ahead of `ProcessVectorTrackLinear(float)` (gHandShaker 56 to 44) and sixteen
`ArrestPadN` declarations after gHCM's `extern` (the string 0 to 16, FAKEMATCH #2205). HeliChaseCam's window is 13
wide, so it can't have more than 6 of room both ways; it's left at 10 (3 fewer, 9 more), as headers mostly grow. After
any accept in Camera.cpp check all four numbers, the string's too.
