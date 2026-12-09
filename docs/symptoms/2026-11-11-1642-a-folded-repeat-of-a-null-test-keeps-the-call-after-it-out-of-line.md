# A folded repeat of a null test keeps the call after it out of line

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** a small inline in an `&&` chain is inlined where the original calls its out-of-line copy, and the logging
compiler has it just under `inlT`. `CTaskComplexKillPedOnFoot::CreateFirstSubTask` (62b490, #254):
`CPedType::IsGangType(pPed->GetPedType())` in the pistol test scored `early=20 weighted=71` (inlT=74), where the
original calls dummy_5FE9C0. Its sibling `CreateNextSubTask` (62b150) has the same test and calls it, at
`weighted=667` inside a switch.

**Seen:** nothing ahead of the test in the function moved it (the health test or the IsPlayer test taken away, a vector
local for the distance, Android's ternary for the player pointer, nested `if`s for the outer test or the ped-type test,
`== true`/`!= NULL` on the terms, `&& true`): all 71. A term ahead of the call in the same chain did: `m_pTargetPed &&` at
the front, as in CreateNextSubTask, gave 125, but it's a real test (`mov eax, [esi + 10h]; test eax, eax`), as a call
lies between it and the function's own null test. A second `pPlayerPed &&` ahead of
`pPlayerPed->GetPlayerData()->m_bStoppedMoving`, which is how CreateNextSubTask writes that term, also gave 125, and cl
folds it away (the pointer is in ebx and was just tested): the function matched.

So a test cl folds away still counts in how cold the call's block looks, as `if (pEngine && pEngine)` did in
[2026-11-11-1540's train](2026-11-11-1540-a-calls-inline-weight-follows-the-loops-and-branches-ahead-of-it.md), and a
real `&&` term counts about x1.75 there.

**Try:** when an inline in a condition chain is a little under `inlT`, look at a sibling function with the same test for
a repeated term, such as a null test of a pointer already tested, and measure it with the logging compiler before
comparing bytes. It isn't Android's form, so tag it (#1731).

**More (2026-11-13, free1):** `CPed::PositionPedOutOfCollision` (5e0820) needed TWO folded levels: the car node's
`GetCoors() - vecCarPosition` scored `early=14 weighted=29` (74 keeps it out). `if (bUseNodes && !ResultCarNode.IsEmpty())`
inside `if (!ResultCarNode.IsEmpty())`, both always true there, matched (FAKEMATCH #2303). `if (bUseNodes)` alone (a
parameter the enclosing `else if (bUseNodes)` already tested), `!ResultCarNode.IsEmpty() &&` added to the comparison's own
`if`, and `bUseNodes &&` added to the outer test changed nothing, so not every folded test counts: a repeated test as its
own nested `if` did.
