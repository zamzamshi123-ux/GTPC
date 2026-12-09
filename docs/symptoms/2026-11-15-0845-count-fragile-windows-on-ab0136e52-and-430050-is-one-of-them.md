# Count-fragile windows on ab0136e52, and 430050 is one of them

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** you need to know how many symbols a header or source change may add or remove before a count-fragile
function flips, and the maps you have were measured before #2572 (`/FI` sweeps then could return a stale object:
2026-11-15-0141, 2026-11-15-0251) or before #2587 and #2595 moved the counts.

**Try:** these maps, measured on origin/main ab0136e52 after `tools/verify-cache.py --cache build` (468 cached objects,
0 bad) and a matching build. Each was made with `try-func.py <unit> --flags /FI<file of N declarations>`, one file per
N, for N + 1 = shifts 0 to 84, eight runs at once. Every matched function of each unit was compared, and only the ones
below ever fail. Every map repeats with period 64 (84 down to 64 give the same as 20 down to 0), so a shift of -k is the
one at 64 - k. Thirty points re-run one at a time gave the same answers. Pads at the top of the .cpp gave the same
answers as `/FI` at 14 edge points in Camera.cpp, ControllerConfig.cpp and Init_overlay.cpp. The figures are the
shifts that match, from -20 to +64:

| function | at the top of the unit (`/FI`) |
|---|---|
| Camera 518500 | -20..+8, +10..+23, +25, +33..+64 |
| Camera 51a740 | -10..-8, -3..+9, +24..+31, +54..+56, +61..+64 |
| Camera 51b120 | -19..+23, +45..+64 |
| Stats 55a780 | -20..-19, -17..-15, -12..-7, -5..-4, -2, 0..+1, +4..+6, +8, +14..+15, +22..+25, +29..+31, +33, +35..+38, +41, +44..+45, +47..+49, +52..+57, +59..+60, +62, +64 |
| Init_overlay 5bd830 | -20..-2, 0, +16..+62, +64 |
| ControllerConfig 52fe10 | -20..-18, -13..-12, -7..-5, -1..+17, +20, +22, +24, +26, +28, +30, +32, +34..+42, +44..+46, +51..+52, +57..+59, +63..+64 |
| PedGroup 5f8180 | 0, +64 |
| shopping 49b6a0 | -20..-4, -1..+60, +63..+64 |
| EventHandler 4c2610 | -13..+41, +51..+64 |
| train 6f8170 | -20..-18, -16..+46, +48..+64 |
| carctrl 430050 | -20..+17, +20..+35, +39..+64 |

So the tight ones are PedGroup (0 only), Init_overlay (0 only, nothing from -1 to +15) and Stats (0 and +1).

N struct pads after WeaponInfo.h:229 (in CWeaponInfo, after `GetAnimFireTime`) or after ModelInfo.h's `AddPedModel`
line give the same maps but for two functions. 518500 matches at -1..+8, +10, +18..+23, +25 and +63..+64 at both lines,
where the top of the file gives -20..+8 and more. It reads symbols on both sides of those lines. `TheCamera`,
`FindPlayerPed`, CCam's methods and CTimer's statics come before them, and `nUsingWhichCamera`, the `BUSTED` string,
`TheText` and `CMessages::AddBigMessage` come after. A top shift moves both groups, and a header edit moves only the
later one. 52fe10 also matches at +43 after WeaponInfo.h:254. ControllerConfig.cpp doesn't read ModelInfo.h. The
refinement in 2026-11-15-0141 still holds, so measure a header edit with pads at its own line.

430050 `CCarCtrl::GenerateOneRandomCar` (matched in #2544) is new to the list. At shifts +18..+19 and +36..+38 the
two globals of its first car-count sum (+61..+83) swap ecx and edx (`add ecx, edx` for `add edx, ecx`), and the two
stack stores around them swap order. carctrl.cpp's
4341c0 and 435830 then fail too, only because their calls into it are followed. Under `/DNONMATCHING` the same
window is at +2..+3 and +20..+22, as the drafts above declare 16 more symbols.

None of the drafts in these units matches at any shift from 0 to 84: Camera 51b850 and 527fa0, ControllerConfig 52f590
and 531f20, PedGroup 5f8900, shopping 49ae70, 49af10 and 49b010, carctrl's six, and specialfx 723750.

518500's two groups, pinned with pads (cntblk, 2026-11-15): the earlier symbol sits between Placeable.h's `CMatrixLink`
(line 202) and WeaponInfo.h's getters (line 239), and the later one after text.h's `class CText` line (`CText::Get` or
`TheText`): pads anywhere from Ped.h's `class CPed` down to text.h's `class CText` move it, pads after Camera.cpp's last
`#include` don't. The later group's shift less the earlier group's must stay in -1..+8. An edit that changes both groups
by different amounts (a +2 in Placeable.h with a +7 / -9 pair further down) fails at -2 and is fixed by any +1..+9 that
only Camera.cpp reads between the two, such as TaskPolice.h's DWARF declarations.
