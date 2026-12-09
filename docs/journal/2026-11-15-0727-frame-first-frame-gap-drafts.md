# 2026-11-15: drafts whose first difference is the frame (frame)

**Done:** ranked every game draft with `rank-drafts.py --part Game` with and without `--stack`, and read the first
hunks of the ones the stack mask changes. The frame-first ones: 5d8590, 6ea260, 6e91d0, 70fae0, 710310, 51b850,
5d9900, 604500 and the big Automobile/Camera ones. 5ea220, 588050 and 557530 drop to 0 or 1 with the mask, but their
first difference is an operand order, not a slot.

- 6ea260 CWaterLevel::RenderWakeSegment MATCHES: `fLocalX = q; fLocalX -= Floor(fLocalX);` on one line per
  coordinate (the original keeps the quotient and the fraction in one slot), and the four wake heights without the
  brackets. RenderBoatWakes (6ed9a0) still matches.
- 5d8590 sub_5d8590: the frame now matches (36 to 8 bytes). Each sector fraction is written in both arms of the low-bit
  test. Left: vecMove's x*x/y*y order and the dot product's x term.
- #2371 CPlane::PreRender: the three fAngle splits can't be this build's text. cl passes a named float through its
  slot, as the elevators do, and the original pushes the rudder's and ailerons' angles straight from the x87 stack. The
  three FAKEMATCH comments are now notes. Android's propeller form keeps the frame and is 8 bytes off: the
  hydraulics test's load order, a temporary count. The unused ints and the bracket stay tagged.
- 6e91d0: the 16 bytes are four locals (P1's and P4's big and small waves) the original copies with integer moves and
  ours copy-propagates from the parameters. That's not a list order, and nothing found stops the propagation.
- 70fae0: `vecLocalLight` as one expression of `invMatrix *` products gives 0x13c (1574 bytes); the original is
  0x148, between that and our 0x154. No form gives it.

**Next:** 5d8590's two operand orders (rule 2/5 of 2026-11-12-1732: vecMove.x must be first referenced after
vecMove.y and after vecForward.x). 6e91d0: find what stops cl's copy propagation of a by-value parameter's member
(an escape of P1's address, or a tracking limit).

Tools: build/frame/ in .wt/frame (tv.py runs text variants through try-func serially; apply.py applies one).
