# 2026-11-16: ComputeEntityBoundingBoxCornersUncached's centre lea (bb2)

**Done:** tried 5f1fa0's last hunk outside the sphere loop: the original computes center's address (`lea ecx,
[esp + 60h]`) right before `push ecx`, and the draft hoists it to the second instruction of the radius block, which
shifts everything after it by 4 bytes. Eight forms of the centre statement, none of them changing the `lea`: the sum's
operands turned round, `0.5f *` first, `const`, `CVector center; center = ...` (1450 bytes), `/ 2.0f` (185), world_center
declared first, the centre ahead of the SizeBB lines (179 bytes, the same 65 lines), and the sum passed to FromMultiply
as a temporary (2681). Each is recorded in the draft's comment. No code change.

**Learned:** the `lea` doesn't move with the centre statement's form, order or declaration, so it's probably placed by
the same temporary numbering that keeps the sphere loop's base and index the wrong way round (asm14's note), not by this
statement.

**Next:** both hunks look like they wait on the number of temporaries ahead of the sphere loop.
