# A struct local's split members are numbered at their first IL reference, from pools with holes, so only an earlier reference moves one

Family: order

**Symptom:** a sum of two struct locals' members comes out the other way round, and the commute log shows the members
(split members, `_Name$+offset$n`) with numbers far apart that don't follow the declarations. Declaring the locals in
another order changes nothing.

**Try:** read each member's number as the point where it is first referenced in the IL. pd3 compiled
`CRoadBlocks::CreateRoadBlockBetween2Points` with logging cl 13, with TowardPlayerUnit.y stored first and #2751's
block removed. The `+= GetTranslate()` sums use these:

| member | OurMat's translation | BoxMinTrans | BoxMaxTrans |
|---|---|---|---|
| x | $1193 | $897 | $907 |
| y | $1194 | $1165 | $1169 |
| z | $1162 | $1167 | $1171 |

BoxMinTrans.x took a hole in an old pool ($897), while its y and z got fresh numbers. Ranks are 32 x the number
(`_BoxMinTrans$+0$897 1.7020`, `_OurMat$+48$1193 1.9520`), and the higher rank goes first, so `add _OurMat$+48$1193
_BoxMinTrans$+0$897` puts OurMat first, where the original takes the box member first in all three sums. Declaring
OurMat first or last, or the boxes first, left the function 196 bytes off. Writing `OurMat.tz` directly changed
nothing. Only a first reference to tx and ty ahead of the boxes would move them, and nothing natural touches them
there: SetTranslateOnly is the out-of-line 460c50. So #2751's block stays tagged.

The same holds for split members across sites. In `CTrain::DoTrainGenerationAndRemoval`, #2101's eight
`Magnitude2D` sites have x members 343, 577, 588, 597, 606 and 711 with no pad. Sites 2 to 5 fill one pool (577 to
608), and the SF loop's x spills to 711 in the next pool, past 682, where its rank no longer beats y's. A payment
there has to free about 7 numbers between the train loop and the SF loop, or add about 20 ahead of them (pd3's
`~/.cache/gtasa-pc/fm/pd3/lc/`, `kit/mag.py`).
