# A count-fragile function sees only the symbols ahead of it, so pads after it do nothing and moving a declaration past it is a lever

Family: tools

**Symptom:** a change removes or moves declarations in a file with a count-fragile function
([count-fragile functions](../decompiling.md#count-fragile-functions)) and the function goes out of its window, and a
pad to pay it back at the end of the file changes nothing. stw (#3665): Stats.cpp's 18 `extern` TweakFloat
declarations at the top became `static TweakFloat X = v;` definitions before their users, and
`CStats::ConstructStatLine` (55a780) went 1 byte off (at +8b3). Its window then needed +2..+7 or -1 symbols ahead of
it; pads appended at the end of Stats.cpp left it as it was, while one or two just before it moved it as a
top-of-file pad does.

**Try:** count only what's declared ahead of the function, and pay there. stw paid -1 by moving the PC-only
`bHideStatUpdateMessages` (no DWARF, no Android text) from the top of the file to just before its first user, after
55a780, which leaves the room at -2..0 (crO's map agrees,
[11-21-0444](2026-11-21-0444-a-diffs-count-cost-per-fragile-unit-is-predicted-from-one-logging-compile-per-unit-and-a-64-shift-map.md)):

```cpp
// PC only: CheckForStatsMessage and DisplayScriptStatUpdateMessage show nothing while it's set (as in Draw.cpp). There's
// no DWARF for it, so where the original declared it is unknown; it's declared here, ahead of its first user. At the top of
// the file it would put ConstructStatLine one symbol out of its window (above)
// real name unknown: named from its use in CStats::CheckForStatsMessage (was unk_b6f065)
extern "C" bool bHideStatUpdateMessages;
```

Nothing backs that position, so it is a count lever like a pad: #3667 is its FAKEMATCH issue. The pay-off it waits
for is a declaration libGTASA's DWARF has and no unit defines, +2..+7 of them in a header Stats.cpp reads ahead of
55a780. One lead costs it +1: libGTASA defines the eight stats lists in Core/StatsDisplayList.h (lines 21-313,
external), and moving them there costs 55a780 the include's symbol, so the window then needs +1..+6 (or -2..-4 with
the declaration moved); no backed payment was found (a `gString` redeclaration and loadingscreen.h are free under the
precompiled header, and every CStats member and local static is declared already).

**Paid (pay8, #3676, closes #3667):** the lists went into a new `src/Game/Core/StatsDisplayList.h`, included right
after Stats.h as Android's Stats.cpp:19 has it (.data at 8cd8a0 unchanged), and `bHideStatUpdateMessages` went back to
the top of the file. Those cost 55a780 2 symbols. Two declarations from libGTASA's FileLoader.h, which no libGTASA unit
defines and PC doesn't have (its `LoadObjectTypes` has no mlo or xtra section), paid 4 more, each at the DWARF's place
after the declaration Android's header has before it:

```cpp
    static int32 LoadTimeObject(const char *pLine);
    // libGTASA's DWARF declares this (FileLoader.h:174), after LoadTimeObject as Android's header has it (its :133); no
    // libGTASA unit defines it, nor does PC, whose LoadObjectTypes has no mlo section: a payment (#3499) ...
    static int32 LoadMLO(const char *pLine);
```

and `static void LoadXtraCompsObject(const char *pLine);` (:181) after LoadPedObject. Stats sits at +6 of its 3..8 run,
so its room went from -2..0 to -3..+2. FileLoader.h's other fragile readers, Init_overlay (-25..+23) and shopping
(-29..+32), kept their functions. So a pad after the function does nothing, but a backed payment ahead of it in a
header the unit reads does.

**Below every key (pay12, #3786).** The same goes for a whole unit. A change in a function defined below every key of
every fragile function in its file costs nothing. #3774 reordered Camera.cpp into the original's emission order, which
put `CCamera::Process` (Camera.cpp:13980) below all of Camera's keys. inl (#3772) had left the DWARF's `TempBeta`
local (12521) and inlined `MakeAngleLessThan180` call (12692) out with "Camera has no room". pay12 added them
(Camera.cpp:14108, 14221-14222). They cost 0 symbols in every fragile unit, with the same bytes, since cl drops the dead
computation. So after a definition reorder, re-measure the leads whose cost was "no room" in that file: for the
functions now below every key, the cost is 0.

**Unused DWARF locals there (cam2, #3806).** cam2 added the DWARF locals `CCamera::Process` (Camera.cpp:13980 at
7d6acca58, still below every key) lacked: `CVector Right` moved to the line before FinalSource's (12319 < 12320), and
the unused `DebugFinalFOV = 1.0f` (on FinalFOV's line, 12326), `Length = 0.0f` (12332) and `TemporaryDistanceGround =
0.0f` (12522), as Android's text has them. cwpredict priced them at 0 in every unit, and every fragile function kept
its bytes. The function's own code can still differ: FinalFOV's `= 1.0f`, which the DWARF's location list starts
with, changes `CCamera::Process`, so it stayed out with a comment at the site (as did `CCam::RotCamIfInFrontCar`'s
ForwardResult, 8596, for its own function). Above a key it isn't free:
`SourceBeforeChange` in `CCam::ProcessPedsDeadBaby` (Camera.cpp:6282) and `bool bClippingIsSetNear = false;` in
`CCamera::CameraColDetAndReact` (:6564) come before gHCM (:7467) and BirdyCam's `persistantLampPostPosBirdy` (:8123),
which cwpredict put at +2, and cwprobe measured Camera's room going from -8..+4 to -9..+3. Moving
`Process_1rstPersonPedOnPC`'s four stick locals from the ped block to the outer one (DWARF 5006-5009) was net 0: a
local's block doesn't change its count.
