# 2026-11-11: AddWakePoint, and what moves a commutative load order

**Done:** went through the game drafts at `draft_scores` 0.93 and up that the last pass hadn't tried (a batch diff of
190, then a closer look at the few-byte ones). `CBoat::AddWakePoint` (6f2550, #283) matches: `i > 0` for the shift
loop's test gives the original's `jbe`, and a float local for the speed pairs the distance's two inlined
`GetPosition().x` copies the original's way (FAKEMATCH #1590). `CustomPipeRenderCB` (5d9900, #225), the only caller of
`D3D9GetTransScaleVector`, stays a draft: its comment now says what differs besides the frame (two callees cl inlines
that the original calls, a colour copied byte by byte).

**Learned:** the operand order of a commutative pair of loads moves with the memory accesses ahead of one operand's
first use in the function, and with nothing else tried (declarations, dead locals, other functions):
[the symptom](../symptoms/2026-11-11-0000-commutative-load-order-follows-the-accesses-before-an-operands-first-use.md).
So the lever for that family is upstream of the expression, and an accessor or named temporary there is the likely
natural difference; the expression's own form never changed it.

**Decided:** most of the few-byte drafts left are scheduling (a load or store one instruction early), epilogue order
(`fstp st(0)` around the pops: `CTaskComplexTrackEntity::CalcTargetPos`, `CTrailer::ProcessAI`) or this operand order;
none moved in a handful of tries each, and their comments already list what was tried, so they're unchanged.

**Next:** for the operand-order drafts (`CCheckpoints::Update`, `AdditionalOptionInput`, `DrawPlayerInfo`,
`FireInstantHitFromCar`, `ProcessSwingingDoor`), try accessors or temporaries ahead of the operands' first uses. In
`CCheckpoints::Update` a `float` copy of `m_multiSize` for the first two tests fixes z and breaks y, so it does respond.
