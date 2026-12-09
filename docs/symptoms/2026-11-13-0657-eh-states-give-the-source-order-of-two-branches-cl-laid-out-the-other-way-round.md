# EH states give the source order of two branches cl laid out the other way round

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** a function tests `a || b` at the top and its two big branches come in the opposite order to the
reference source's: `je far; ... je far;`, then the else branch, a `jmp` to a shared tail, and the then branch out of
line at the end. Written with the branches swapped to follow the layout (`if (!a && !b) { else } else { then }`) the
code lines up, but each `new[]`'s EH state is the other one's (`mov [esp + 23Ch], 1` where the original stores 0).
`CAnimManager::LoadAnimFile` (4d47f0): the old-format loader comes first and the ANP2/ANP3 one last.

**Try:** keep the source's order and give the branches one shared tail. EH states are numbered in source order, so the
branch whose `new` has state 0 is the first in the source whatever the layout. With `if (a || b) { X; return; } Y;`
(Android's) cl lays X out first; with `if (a || b) { X } else { Y }` and the common last statement after both, cl's
layout pass pulls Y up behind the two tests by itself and X goes to the end, as the original has it, with the states
right. Both orders of the source give the same layout here, so only the state numbers tell them apart.
