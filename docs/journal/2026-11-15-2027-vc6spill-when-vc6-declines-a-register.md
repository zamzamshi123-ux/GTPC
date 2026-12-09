# vc6spill: when VC6 declines a range a register (IDA on a copy of VC6 C2)

Question: what makes VC6 leave a range uncoloured (spilled or split) rather than colour it, so that drafts needing
"no register" for a range (80e270's vertices entry piece, 761170's lighting, 74ca90's range 28) can be reasoned about.

Read VC6 C2's colouring loop and its helpers on a copy (ida/vc6spill/NOTES.md has the addresses and names). Found a
WEIGHT per range besides the prio, the rule for weight <= 0 (put back once, then split or spilled), the immediate drop
of every neighbour whose last free register is taken, how a dropped range is cut into pieces, and the re-prune of
pieces with weight <= 0. Symptom: 2026-11-15-2027-vc6-a-range-gets-no-register-when-*.md.

Checks with the logging VC6 and a new hook (ida/vc6spill/kit/sphook.py: npw/split/spill/drop lines):
- t1: a parameter read once (a, b) has weight 2 - 2 = 0 and never reaches colouring; c's weight 4 = 2+4-2 as logged.
- t2: parameters are reloaded at first use, so five of them never compete for callee-saved registers.
- t3: x2 takes ebp, and x3, x4, x5, n and the zero are dropped in the same step; x3 (two reads in its last block)
  gets a reload piece of weight 2 and esi, single reads become memory operands, as predicted.
- t4/t5: the same with x4 read twice: a piece of weight 2*2 - 2 = 2, coloured (ecx).
- 80e270: predicted that one extra zero store to memory in the render-state block lifts the zero's piece 21 from
  weight 0 to 1 and that it then takes ebx before vertices' piece 84. The log agreed (21 prio -36 weight 1 -> ebx;
  84 dropped). The entry then reads as the SDK object's (226 -> 187 off). The probe isn't kept: the SDK object
  has the same zero uses, so the original's piece 21 must take one memory use from a neighbouring zero piece.
  The draft records this requirement.
- 761170: lighting (one range over both arms, prio -58, weight 38) is dropped in pass 4 when curLight (prio -28) takes
  ebx, its last free register. Requirement recorded.

No draft matched. 7c90d0 was claimed but not reached. 74ca90 was held elsewhere (#2669): see the lead in the PR body.
