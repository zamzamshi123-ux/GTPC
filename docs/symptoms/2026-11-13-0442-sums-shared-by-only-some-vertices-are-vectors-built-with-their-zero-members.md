# Sums shared by only some of the vertices are vectors built with their zero members

Folded into docs/decompiling.md#floats on 2026-11-14.

Family: floats

**Symptom:** four vertices are a centre plus or minus two offsets, and the original computes `Coors.x - Offset1` once
for two of them but `Offset1 + Coors.x`, `Offset2 + Coors.y` and `Coors.y - Offset2` twice each, with both offsets and a
copy of `Coors.y` on the x87 stack. With the offsets as floats cl shares all four sums and spills one offset; with
Android's `CVector Offset1, Offset2` and `Offset1.y = 0.0f; Offset2.x = 0.0f;` ahead of the loop it shares
`Coors.x + Offset1.x` as well and keeps `Offset1.x` in memory. `CClouds::RenderBottomFromHeight` (7154b0), 360 and 1057
bytes off.

**Try:** keep Android's sums with all their members (`Coors.x - Offset1.x + Offset2.x`, `Coors.y - Offset1.y +
Offset2.y`, and so on) and build each offset with a constructor where it's set, zero members included:
`Offset1 = CVector(RandomArray[...] * 100.0f + 60.0f, 0.0f, 0.0f);`. That matched but for 4 bytes. What's shared is then
what the trees share before the zeros are folded away: `(Coors.x - Offset1.x)` under a `+` and a `-`, and the same for
y, which is the copy of `Coors.y`. A three-term sum is sorted as one list first, by the operands' symbol numbers: with
the zeros set ahead of the loop the logging compiler's `commute` line for `Coors.x + Offset1.x + Offset2.x` was
`_Offset1$+0$289 _Coors$+0$30 _Offset2$+0$19`, the zero member last, which leaves `Offset1.x + Coors.x` as a subtree to
share with the next vertex's. The same loop already built `Coors` from a temporary (`Coors = CVector(...)`), which is
what pointed at constructors for the offsets too.

The last 4 bytes were two reloads after the loop the other way round (`mov ebp, [CloudsR]`; `mov esi, [Alpha2]` against
the original's `esi` first), both locals being spilled round the loop: Android's highlights, which read the time
cycle's getters again (`MIN(255.0f, CTimeCycle::GetFluffyCloudsBottomRed() * 2.0f + 20.0f)`) where the draft read the
`CloudsR` local, gave the original's order, with the same instructions everywhere else. **Unconfirmed** why: the two
reloads are in block order in the scheduler's log, so it's the order the spills were made in.
