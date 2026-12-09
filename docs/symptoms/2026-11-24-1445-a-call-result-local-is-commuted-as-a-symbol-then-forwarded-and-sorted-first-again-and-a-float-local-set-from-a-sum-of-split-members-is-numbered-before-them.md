# A call-result local is commuted as a symbol, then forwarded and sorted first again, and a float local set from a sum of split members is numbered before them

Family: order

**Symptom:** a tag keeps a dead block or a repeated always-true test only to fix an operand order: an `lea`'s base and
index, or the order a sum loads its terms. Under the 2026-11-24 ruling it's steering and stays tagged, and paying it
needs a plain form that gives the same order. msc tried two such tags with cl 13's logging compiler
(`~/.cache/gtasa-pc/fm/msc/lg/`) and found why the plain forms fail.

**Try:** read the commute and numbering lines before writing variants. There are two facts to check first.

**A call's result stays first however the sum is written** (#2356, CPlayerPed::ProcessAnimGroups 6098f0). This
extends [11-14-0147](2026-11-14-0147-a-call-result-forwarded-into-a-sum-always-sorts-first.md). Written as Android
does, with the call's result in a local in the same block as the sum, the log has two commute passes on line 361:

- First the local is still a symbol, and two symbols sort by number:
  `add _motionGroup$56302$7 1.00e0 _nGroupChoice$$4 1.0080`.
- A later pass has forwarded the call into the sum: `add (sub _nGroupChoice$$4 #54) 102.011b (op654 label ?12)
  803.a922 -> (op654 label ?12) (sub ...)`. The call's major rank 803 puts it first, so it becomes the lea's base.

So the written order of the operands can't choose the base, as the later pass decides. Only a block boundary keeps the
result a symbol, and that's what the tag's repeated `bMotionHasFatAnims` test does (PlayerPed.cpp:286-289).

libGTASA's columns back `nGroupChoice + motionGroup - ANIM_PLAYER_PED` with a cast prefix 20 columns wide,
`(enum AssocGroupId)(`. Line 2247 has the `+` at 58 and the `-` at 72, a gap of 14, the 11 characters of the middle
operand. Android's order gives a gap of 15. msc tried 12 forms (casts, brackets, the offset first, a `const`, enum or
`uint32` motionGroup, nGroupChoice or requiredMotionGroup as the destination), and each is still 1 byte off at +152.

**A float local initialised from a sum is numbered before its operands** (#2739's first site, CRope::Update 557530).
A split member is numbered at its first read
([11-15-2350](2026-11-15-2350-a-dead-flag-block-renumbers-split-members-and-late-temps.md)). But in
`float DotPr = Diff.x * WeightSpeed.x + ...;` (Ropes.cpp:682) the destination is numbered first. Without the tag's
dead block (msc's rp0) the log has `_DotPr$46066$336`, then `_Diff+0$337`, `_WeightSpeed+0$338`, `_Diff+4$340`,
`_WeightSpeed+4$342`, `_Diff+8$344` and `_WeightSpeed+8$346`, and the function is 15 bytes off at +8b1. With the block
(Ropes.cpp:671-675), its reads come first: WeightSpeed.y 338, WeightSpeed.x 339, Diff.y 341, WeightSpeed.z 343,
Diff.z 345, then DotPr 346 and Diff.x 347. No order of the sum's terms can number members ahead of DotPr. That needs
a real read of Diff.y, Diff.z and WeightSpeed's members, without Diff.x, after the `-=` and `Normalise` above and
before DotPr, and no readable statement does that. The tag stays.

Both are levers to check before measuring forms on any operand-order tag. If the commute log shows a call's 803 rank,
or the destination's number below its operands', no plain rewrite of that expression will move it. msc's variants
and runs are in `~/.cache/gtasa-pc/fm/msc/` (v/, runs/, lg/).
