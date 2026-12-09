# 2026-11-15: every RenderWare draft classified by the cause of its first difference (rwsweep)

**Done:** compiled every file with a RW draft under the logging VC6 (/DNONMATCHING) and diffed each of the 25 drafts
against its SDK object (helpers/sdk/oc.py, raw and registers masked). Each draft is classed by its FIRST differing
instruction; 16 drafts' comments gain a dated (rwsweep) note with the class and the exact requirement. No code
changes, no matches. Full table: nearmiss/rw-classify.txt.

- COLOURING (7): 74ca90, 75e5e0, 761170, 7c8060, 7f5b10, 80e270, 7c90d0 (also frame). 7c8060 read with rothook: the
  matrix cache's load is a round-robin pick that agrees once the colours do; the gap is meshRLECount's split piece
  (prio 56, only eax free) against dispatch's byte range (prio 64, only edx free).
- FRAME LAYOUT (5): 754e20 (one more 4-byte slot at the bottom in the SDK), 7578c0, 7c9680, 805f40 (RwError slots),
  8149e0. In 7578c0, 7c9680 and 8149e0 the registers are (nearly) right and the masked lines are slot offsets.
- OPERAND RANK / commute (5): 752320 and the four skind3d9generic blends.
- STRUCTURE (2): 75f0b0 and 81f360, whose SDK objects are later revisions.
- From earlier passes, not worked here: ROTATION 763310, 816a80; RANGE-NUMBER 749f70, 7ffff0; HOISTING 759790.
- No draft's first difference is a sim6 scheduler priority.

#2618's stepped-pointer store order was tried on the blends: their stores are already in the SDK's order, and a
stepped RwReal pointer in the blend macros only renumbers temporaries (Blend1Matrix 42 -> 36, the other three worse).
Not kept.

**Next:** frame layout is the largest class without a model: VC6 C2's frame-slot assignment, read in IDA as #2594
and #2606 did for rotation and range numbers, would give exact requirements for five drafts.

Tools: build/rs/ in .wt/rwsweep (vc.sh, tv.py variant runner, slots.py maps our slot offsets to the SDK's from an
`oc.py -a` diff, frame.py lists our frame's named locals from a /FAs listing).
