# The order of a vector's member stores numbers its members

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** a dot product or sum of a vector's terms comes out with two terms the other way round, and its `commute`
line shows those two terms with the same rank (`103.62d0` twice): a tie keeps the order the terms came in, so nothing in
the expression itself turns it round.

**Try:** the order in which the function first stores the vector's members. A local filled member by member gets its
members' numbers in that order, so storing y before x gives y the lower number, and the tie (or any close pair) goes the
other way. `CRoadBlocks::CreateRoadBlockBetween2Points` (4619c0): with Android's `TowardPlayerUnit.x = DiffUnit.y;
TowardPlayerUnit.y = -DiffUnit.x;` the x and y terms of `DotProduct(FindPlayerCoors(-1) - Center, TowardPlayerUnit)`
both rank `62d0` (733*32 + 2*28*32 + 48 against 727*32 + 2*31*32 + 48) and cl sums z, y, x; with the y store first, y is
`$28` and x `$31` and it sums z, x, y as the original, 614 bytes off to 296. cl schedules the two stores the same either
way, so the asm can't show which came first in the source.
