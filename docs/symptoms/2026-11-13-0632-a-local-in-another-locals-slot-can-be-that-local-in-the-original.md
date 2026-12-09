# A local in another local's slot can be that local in the original

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a draft has the original's instructions, and a value the source keeps in a local of its own sits, in the
original, in the stack slot of another local of the same type whose own uses are elsewhere in the function. Other
slots may be in another order too, in a big frame. No declaration order or block moves it. `CBike::ProcessControl`
(6b9250): the bar steer limit's product, three operands on `fSteerLimitNotSkid`, was in `fDistanceLimit`'s slot here and
in `fAdhesiveLimit`'s in the original, and two more groups of slots were elsewhere.

**Try:** count what it would take. From the frame log (docs/decompiling.md#the-stack-frame), a variable joins the
newest slot it doesn't conflict with, so to reach an early slot it has to be packed early, which takes references:
`fSteerLimitNotSkid` needed 5 or more and its statements give 3, with everything else on the x87 stack. A variable that
can't have the references it needs isn't a variable of its own: assign the value to the local whose slot the original
uses (`fAdhesiveLimit = GetAdhesiveLimit(colTempPoint) * ...; if (...) fAdhesiveLimit *= ...;` and then
`fSteerLimitNotSkid = ASin(MIN(1.0f, fAdhesiveLimit / ...))`). That gave every slot of the frame: the slot gained three
references and another lost them, which is what had the other groups sorted elsewhere. It differs from Android's
source, so it's tagged (#2155). `CPed::ProcessEntityCollision` (5e2530) is the same case with the landing speed's 2D
magnitude and `fHitGround`: one variable for both puts every local in the slot the original shares it with, though that
draft's byte count went up (41 to 76), one slot's key being a reference short of the original's order, so its old form
was kept.
