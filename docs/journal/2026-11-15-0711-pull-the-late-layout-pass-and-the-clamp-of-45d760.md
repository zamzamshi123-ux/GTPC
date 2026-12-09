# 2026-11-15: the late layout pass's rules, and 45d760's clamp as two statements (pull)

**Done:** read cl 13's late layout pass (C2 `10761e35`) and its callees in a copy of the block-order study's
database, and checked the rule with tuple dumps taken right before and after the pass (the pass's call site and the
next one) on tiny cases (a return inside a loop, the same with an if/else after the join, an if/else whose join is
fallen into) and on `CReplay::CreatePlayerPed`'s invert-and-pull. The rule is in
`docs/symptoms/2026-11-15-0711-the-late-layout-pass-pulls-*`.

**Learned:** the pull needs only three things: a forward jump followed by a label, a target nothing falls into, and
a run from the target to an unconditional `jmp` or return. No size or loop condition. What it moves down is everything
between the jump and its target. So a backward jump into a join in the original means that, after register
allocation and the jump optimiser, the block in front of the join ended in a jump.

**Applied:**
- 45d760 `CReplay::ProcessLookAroundCam` (the draft lives in replay.cpp; functions.csv files it under player.cpp):
  the clamp is `unk_97fad4 = CMaths::Min(unk_97fad4, 15.0f); unk_97fad4 = CMaths::Max(unk_97fad4, 3.0f);`. The
  stretch from the Magnitude store to the GetPosition() ternary is now the original's (219 -> 209 differing lines by
  `helpers/nren/real.py`); what's left is the CamPos/Dir items of its comment. Still a draft.
- 457410 `CPickup::Update`: the pull is blocked by the register edge block that falls into the join. For the
  original to pull, nothing may fall into the join, so the empty-slot arm's edge into it needed no fix-up: every value
  live into the join was where the join wants it on that edge too. The original reloads `this` from the stack in the
  pickup part, so `this` isn't live in a register into the join there, and there's no edge block. It's the known
  register gap, not a layout one.
- 455000 `CPickups::RenderPickUpText`: the only other draft found with a backward jump into a join that ours lacks
  (scanned those #2583's sweep named). Ours' `merge sunk` keeps the copy of `StringToPrint = gGxtString` that falls
  into the join; the original keeps the Amount arm's. Not solved.

- 4629e0 `CRoadBlocks::GenerateRoadBlocks` (the coordinator's lead, read at the end): its moved chain
  (`bGenerateDynamicRoadBlocks = false` and the script road block) is reached only by conditional jumps and sits last
  when the pass starts, and the pass only brings up an unconditional jump's target, so ours can't move it. The
  original needs an unconditional jump to the chain's head behind the Width arm at that point. Note in the draft.

**Next:** for 455000, a form where the insert arm's copy is the one that goes (the `tail`/`sunk` choice of #2539).
