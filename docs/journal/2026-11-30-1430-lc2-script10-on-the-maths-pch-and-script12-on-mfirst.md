# 2026-11-30: script10.cpp on the maths `.pch` and script12.cpp on the mfirst one (#4475)

**Done:** the last copy out of order in script10.obj and in script12.obj is in place, each by moving the unit to
another of the existing precompiled-header lists, with no change to the unit's text (standing approval (2): measured
better, `.bss` the same, count windows intact):

| unit | list | copy placed |
|-|-|-|
| script10.cpp | SHORT_PCH_UNITS -> **MATHS_PCH_UNITS** | CQuaternion(float, float, float, float) (46ade0) ahead of CMatrix::Translate (46ae00) in the late copies after RemoveFromWaitingForScriptBrainArray |
| script12.cpp | SHORT_PCH_UNITS -> **MFIRST_PCH_UNITS** | DotProduct(CVector2D, CVector2D) (474540) ahead of Camera.h's PersistLookAt (474560), the head of the run |

Found by compiling each unit alone under every list and scoring it as seq2 does (copies out of order in that object):

| list | script10 | script12 | script |
|-|-|-|-|
| none | 5 | 5 | 9 |
| NO_PCH / EMPTY | 2 | 3 | 7 |
| **MATHS** | **0** | 2 | 7 |
| TLATE | 5 | 3 | 7 |
| PLACEABLE | 1 | 3 | 7 |
| **MFIRST** | 2 | **0** | 6 |
| VTIMER | 1 | 3 | 6 |
| ANIM | 1 | 1 | 4 |
| SHORT (main) | 1 | 1 | 4 |

script.cpp has nothing better than its short header (its 4 are EnableControlsScript and nullsub_238's three).

Why it works: under the maths header, script10 parses Quaternion.h itself, ahead of matrix.h's other users, and
Streaming.h and shopping.h at the include lines fpa fitted, so all of script10's runs (46a290 on) come in the
original's order. Under the mfirst header, Rect.h and Vector2D.h come through ColStore.h near the top of the
precompiled list, so DotProduct's `.pch` offset is below Camera.h's copies; Timer.h is still precompiled, so
IsCamTrackScriptRunning and IsCamMoveScriptRunning (474870, 4748a0) stay in place.

Measured on main cbbc1a561:

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too) |
| copies out of order (seq2) | 80 in 23 objects | **78** in 21 (2 fixed, 0 new) |
| own functions out of place | 0 | 0 |
| LINK 7 image (`--link-only --link7`) | 5,941 bytes differ | **5,809** |
| `.bss` (bssdump) | | 0 of 473 objects differ |

`count-windows.py --shifts -2:2 --check config/count-windows.csv` passes (neither unit has a count-fragile function;
every window as main's). ide/vs2002/game.vcproj regenerated (the lists set each file's `.pch`).

**Next:** the same one-unit sweep over every list for the other objects with copies out of order.
