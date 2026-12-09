# The late layout pass pulls a forward jump's target up only when nothing falls into it

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** the original has an arm laid out after the join and the join's code up to the next unconditional
`jmp`, and the arm jumps back up to the join. Ours has the same instructions with the arm right before the join,
falling into it, and a `jmp` over the arm. `blocks ... pull` lines in the logging compiler are what make the
original's shape; a missing one is the gap.

**The rule** (C2 `10761e35`, read in an annotated copy and checked with tuple dumps before and after the pass on
tiny cases, `CReplay::CreatePlayerPed` and 45d760). It runs after register allocation and the jump optimiser, on the
instruction list as they left it, in two loops.

1. The pull loop walks the list once, in order. At a `jcc L1` followed directly by `jmp L2` it tries L2, and if that
   can't be pulled it tries L1, inverting the pair first (`invert` line). At a lone `jmp L` it tries L. A target L can
   be pulled behind the jump J when all of these hold: the next item after J is a label other than L; L is further
   down the list than J (forward jumps only); the last real instruction before L, skipping labels, is an
   unconditional `jmp` or a return, so nothing falls into L; and the code from L runs to an unconditional `jmp` or
   return E (it may pass conditional jumps and other labels on the way). Then J is deleted, L up to E comes right
   after J's block, and whatever lay between J and L goes down to just after E. The scan carries on inside the code
   it pulled, so pulls chain. There is no size limit and no loop test.
2. The second loop, for each `jmp L`, first deletes it if it jumps to the next instruction; else if L's block (up to
   its first jump of any kind) has no label inside and the instruction before L is a `jmp` elsewhere, the block is
   moved after the jump (`move`); else a block that ends in a `jmp` or return is copied in place of the jump when it
   costs at most 20 and holds no call (`copy`).

So a join is pulled up behind one arm's `jmp` exactly when the block in front of it, at that point, ends in a `jmp`
or return. In reverse postorder (#2564) the jcc's target arm lands right before the join and falls into it, so the
pull needs something that makes that arm end in a jump: a block between it and the join, or the arm's fall-through
threaded elsewhere before register allocation. A register edge block that falls into the join (457410) has the
opposite effect: it makes the join fallen into and blocks the pull.

**Try:** find what sits between the late arm and the join in the original. For `CReplay::ProcessLookAroundCam`
(45d760) it was a second test: the clamp is `unk_97fad4 = CMaths::Min(unk_97fad4, 15.0f); unk_97fad4 =
CMaths::Max(unk_97fad4, 3.0f);`. Max's test reads the global, which Min's 15.0 path has just stored, so that path is
threaded past it (`retarget known`) and its store dies under Max's; the 15.0 arm then ends in a `jmp` with Max's
test in front of the join, and `pull` gives the original's layout byte for byte. No one-`if` form can do it: with the
15.0 arm as the jcc's target it always lands right before the join. `CPickups::RenderPickUpText` (455000) has the same
shape; there ours' `merge sunk` keeps the copy of `StringToPrint = gGxtString` that falls into the join, where the
original keeps the other one (not solved). To see the list as the pass gets it, hook the pass's call at `10756f31`
and the next at `10756f4b` with the block-order study's dump kit (`ida/pull/kit/xdump.py`).
