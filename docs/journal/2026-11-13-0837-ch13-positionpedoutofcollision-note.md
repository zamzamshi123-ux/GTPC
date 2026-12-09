# 2026-11-13: CPed::PositionPedOutOfCollision's operator- in numbers (ch13)

**Done** (#23, Game/Peds/Ped.cpp): `CPed::PositionPedOutOfCollision` (5e0820) read against the asm and the inliner's
log; code unchanged (305 bytes, 44 aligned lines on today's main), its comment gains the numbers.

**Learned:** the function has five `operator-` sites. Four score `early=11`, under `inlS + 5`, and inline whatever
their block; only the car node's (its first argument is `GetCoors()`'s returned vector) scores `early=14` and is
decided by the weight, 29 against 74. So the original's out-of-line call is a matter of that one block's frequency:
0.24 in the draft, 0.072 or less in the original by the weight formula (docs/symptoms/2026-11-13-0801-the-inline-weight-...). One more level round the comparison gives 47
(three forms, all the same), and the asm has no test there. The function's one `for` leaks its loop onto everything
after it; written as a loop that doesn't, 791 aligned lines change, so that isn't it either.

**Next:** find what makes that block about 3.3 times colder with the code ahead of it unchanged: read which
statements between the loop and the nodes branch the original lays out as returns (each counts 0.7).
