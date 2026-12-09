# A pad's matching counts say whether it is a residue, a threshold or a window

Family: tools

**Symptom:** a numbering pad (unused locals) is swept again and again at its own count and never shrinks, and nobody
knows which line of the function it fixes or whether anything else could pay for it.

**Try:** compile the file with the logging compiler at several pad counts, keeping the source's line numbers fixed
(the pad's lines blanked, extra locals on one line), with the build's flags, includes and precompiled header
(`/FI build/pch/empty.h /Yu... /Fp build/pch/69af684883eb37cd.pch`), and compare each count with the matching one two
ways: the listing of the function with its frame symbols replaced by their offsets (`$T82807[esp+80]` means nothing
until `$T82807 = -60` is applied, and #1328's difference is only there), and the result order of every `commute` line
(numbers stripped), which names the source line. Commute lines can differ with the same listing (a later sort wins):
trust the listing. Measured on 95b07ad32 (crA):

| issue | function | counts with the matching listing | kind | the site |
|---|---|---|---|---|
| #2371 | CPlane::PreRender | 10, 18 (0-3, 8, 9, 11 differ) | 2 mod 8, above 3 | line 1053's `DotProduct(...GetNormal(), ...)` `$T` (needs 6 mod 8); at 2-3 line 1456's `fAveWheelZ` product instead |
| #1328 | CCarCtrl::GetAIHeliToAttackPlayer | 3, 7, 11, 15 (0-2, 4-6, 8 differ) | 3 mod 4 | no commute line: the frame lists three equal-key GetPosition spill temporaries in another order and two slots swap |
| #2518 | CCarCtrl::SteerAIHeliTowardsTargetCoors | 1, 2, 3, 5, 9 | not 0 mod 4 | as #1328 |
| #2518 | CPad::StartShake_Train | 1, 2, 3, 5, 9 | at least 1 | |
| #2518 | CPed::KillPedWithCar | 1, 2 (3, 5, 9 differ) | window | |
| #2518 | CHeli::ProcessControl (incremented) | 5, 6 | window | lines 131, 222, 228-229 |
| #1153 | CPhysical::ApplyCollision(CEntity *) | 3, 11 (0-2, 4, 5, 7 differ) | 3 mod 8 | |
| #2345 | CBike::ProcessControl | 8 (0-7, 9, 10, 12, 16 differ) | one count | |
| #2351 | CRunningScript::ProcessCommands1200To1299 | 8, 9, 10, 12, 16 (0-7 differ) | at least 8 | line 671's squares |
| #2101 | CTrain::DoTrainGenerationAndRemoval | 20, 21, 24 (0-19, 28 differ) | window | lines 1676, 1774, 1795, 1800 |
| #3014 | CCarCtrl::PickNextNodeRandomly | 5, 6, 7, 9, 13 (0-4 differ) | at least 5 | line 5896's sum |
| #2104 | CCarCtrl::PickNextNodeToFollowPath (+ the increment) | 11, 12, 13, 15 (0-10, 19 differ) | window | lines 4506, 4547 |

A residue pad can be paid with symbols *removed* as well as added (#1328 needs 3 = -1 mod 4: one numbered symbol fewer
does what three more do), a threshold pad by any backed construct with at least that many numbers ahead of its site,
and only a window or one-count pad needs the exact number. These are logging-compiler listings compared with the
matching count's; confirm a new count with try-func before landing it (try-func at 0 for #1328: 4 bytes at +62,
`mov [esp+18h], edx` for `[esp+14h]`).
