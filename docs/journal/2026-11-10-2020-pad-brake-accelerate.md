# 2026-11-10: CPad::GetBrake, GetAccelerate and MeleeAttackJustDown

**Done:** the three drafts match (540080, 5403f0, 540390), with `ButtonTriangleJustDown`'s out-of-line copy (53ef40), which
`MeleeAttackJustDown` now calls as the original does.

**Learned:** the brake and accelerator clamps match with the expression written twice and no local
([a-clamp-written-twice-keeps-the-int](../decompiling.md#registers-locals-and-the-stack-frame-locals)).
`MeleeAttackJustDown` written with the inline helpers (`CircleJustDown()`, `ButtonCrossJustDown()`,
`if (ButtonTriangleJustDown()) return 4;`) inlines the first two and calls the third, which the draft's `? 4 : 0` didn't; it
only failed the name check on `CPad__TriangleJustDown` until 53ef40 was accepted first.

**Next:** the other out-of-line copies at 53ed70 to 53f210 (`SquareJustDown`, `SelectJustDown`, the `JustUp`s) have no caller
in compiled code yet, and `CPad__GetLeftShoulder1` returns a `bool` where the header's `GetLeftShoulder1` is an `int16`.
