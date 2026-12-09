# 2026-11-17: r759c, 759790's arms without the block grouping

**Done:** TriStripStripTris (759790) is unchanged (88, 36 with registers and stack masked, against the exe), notes
only. I tested #3031's levers on scratch copies of the logging C2, with the GroupBlocks gate patched (the threshold,
the jump, and a cave that skips the grouping for one round size). I didn't use IDA. I only disassembled 40
instructions of my own copy (ida/r759c/C2.DLL) with objdump to find the gate.

**Learned:** the block-count lever is dead. The counter is 127 or more, and the bytes are the same with the gate at
127. #3031's condition is also wrong: with bestOffset's 16-range round sent down the one-by-one path, its arms 2 to 5
still store to the home with refs=0 and no kill at any arm. The split itself drops those defs' cost. Source levers
tried (r.py, about 17 s each): the join ahead of the tests through gotos (VC6's colour order puts it after the arms
again: same bytes, or 37 masked); trisUsedTemp ahead of the tests (bestOffset drops with currentAttempt in a round
of 9, 145 masked); Android's `bestOffset = 0;` ahead of the tests with the zero arms empty (the SDK's zero compares
through the first pair, but 85 masked or worse); bestSize = 0 around the i loop (44).

**Next:** read vc6split_Rewrite (10744e94) to find why the piece counts the def in arm 1 and not in arms 2 to 5 (my
guess is the walk order from the first def, but I didn't check it). The kit is helpers/r759c/: gate.py, only.py
(the per-round cave), grp.py (summarises the bestOffset round), and vz.py, vt.py and vj1.py (the variants).
