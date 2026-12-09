# A flag cleared and tested again sends its edges to a far join, whose first predecessor sets the group

Family: locals

**Symptom:** in a big function with a cl 13 group-path region kill pass (symptom 2026-11-17-1249), `this` and other
long-lived values get the wrong registers over the whole second half of the function. The cause is a refusal test
written as `if (refuse) bFlag = false;` and then `if (bFlag) { ... }`, where the original had
`if (!(refuse)) { ... }`. Both forms produce the same jumps in the end, because the store is dead and the jump is threaded.
In CPickup::Update (457410) that one change takes the draft from 208 to 9 lines off.

**What cl 13 does:** the threaded `bFlag = false` edges don't go to the second test's else. They go straight to the
next join where the flag no longer matters (here the `if (State == PICKUP_STATE_ON)` test after the whole else-arm),
through an edge block that collects every such edge in the function. In the first group path, a block joins the group
of its first predecessor in edge-list order. With the store form, that edge block's first predecessor was the refusal
chain's last test (group 5, the x87 group). So the join, the State test and the function's end all went to group 5,
and that moved the kills for `this`, pPlayerPed and &pObject's temporary throughout. Without the store, the
refusal's edges go to the second test's end, and the edge block's first predecessor is a group-1 block. A colour-node
hook that prints each piece's blocks (each live range's set in the blocks' +50h live sets, at `node` time) shows the
difference directly: `this`'s first-part piece is 1-20 and 371-376 in one form, and 1-25 and 282-365 in the other.

**Try:** when a flag is cleared and then tested again (`bPickedUp = false;` ... `if (bPickedUp)`), also try the
negated test that wraps the rest, and check the line table first. In libGTASA, the refusal chain's rows (1437-1443) go
straight to the shake test at 1445, and 1444 has no row. So 1444 held the `{`, and there was no `bPickedUp = false;`
there. The same probe as a wrong program, `return` in place of the store, also shows it (67 lines off): when it helps,
look for a natural form that sends those edges somewhere else.
