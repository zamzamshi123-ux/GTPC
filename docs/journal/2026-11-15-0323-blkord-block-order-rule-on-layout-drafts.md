# 2026-11-15: #2564's block-order rule against the drafts whose notes blame layout (blkord)

**Done:** grepped the game drafts' notes for block order, layout, arm order, placement, fall-through, inversion, `||`
and case order, and ranked the unclaimed ones by try-func's byte gap. Most hits were claimed in the last six hours or
held by running agents (x87, inline verdicts, FAKEMATCH, symbol numbers, RW, #2559's files); of the rest only two have
a gap the notes put on layout. Checked both with the kit's logging dumps (rpo.py agrees with the relink on both files:
18 and 136 functions).

- 5027d0 `CAEWMADecoder::FillBuffer` (395 bytes): the second arm after the loop is not the order rule's doing. Our
  loop is rotated and the arm threaded through the guard to the return (`retarget known` in the `ifc` dump); the
  original's loop has one test and no rotation. Read cl's rotation conditions in C2 (docs/symptoms 2026-11-15-0323).
  `while (a && SUCCEEDED(...))` and the stream test round the body are the same bytes.
- 4e6550 `CAEPedSpeechAudioEntity::AddSayEvent` (691 bytes): the early returns are in line at `order regs`; ebx (and
  ebp) are saved at entry because constant 2's temporary gets ebx in the recolouring round. That's colouring (#2451).

**Learned:** a draft whose arm moved after a loop can be a rotated loop with a threaded guard, not a block order.

**Next:** find the loop form the original's FillBuffer had that cl doesn't rotate (the conditions are in the symptom).
