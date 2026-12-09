# A header inline's kept copy and another unit's inlined body disagree

Family: calls

**Symptom:** the out-of-line copy of a header inline, in the first unit that uses it, has one body, and a function in a
later unit inlines a body that can't be that one. `CMaths::SinTabel`/`CosTabel`'s copies at 4a1340/4a1360 (fxEmitter.cpp)
multiply the radians by 256/2pi inside (`fmul [85a778]`), while `CSprite2d::DrawCircleAtNearClip` (727d60) adds the
hoisted step to the first vertex's table value (`fadd [esp+10h]` at 727ee6) with no multiply after it. With the radians
body and Android's caller, cl gives `fadd; fmul` (0x275 bytes against 0x270), as it doesn't distribute a float
product over an add. The linker keeps the first COMDAT of a name and drops the later ones without comparing them, so
the original's sprite2d.obj was built against another body: the binary shows that much, not why.

**Try:** give the header the kept copy's body and put the other one behind a switch the later unit defines before its
includes, tagged FAKEMATCH: that gives the later unit the IL it had, so its functions don't move (sprite2d.cpp matched
that way). But check every other user of the inline against the original first, with a matching build behind
`try-func.py`: after a build that doesn't match, it compares against that build, so a "matches" then says nothing.
Here the cosine's body had to have its product bracketed, `(Int32)((Arg * SIN_TABLE_SIZE / TWOPI) + SIN_TABLE_SIZE /
4)`, for `RotateVecAboutVec` (4a1780; without it three `t * axis->x * axis->y` come out `y * x * t`, 13 bytes), and
every bracketed form (five tried) put `CWaterLevel::CalculateWavesForCoordinate` (6e6ef0) 7 bytes off, its DotProduct
sum `z + y + x` turned to `x + y + z`, while every unbracketed form (eight tried) left 4a1780 off. Bracketing the
products in `RotateVecAboutVec` instead was 207 bytes off.
