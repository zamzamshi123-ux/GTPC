# 2026-11-14: idax87, cl 13's x87 stack verdict read from C2.DLL; M16 matches as a draft

**Done**

- Read the x87 stack allocator in a copy of cl 13's C2.DLL (P2\color.c): `107a4e49` drives it, `107a3f10` works out each
  instruction's count of unnamed values on the x87 stack and the last-read flags, `107a43c3` the weights and each range's
  definitions and use points, `107a6041` the verdict, `107a68fd` the crossing check and its one repair, `107a6403` the
  in-expression check, `107afc0c` each instruction's stack effect. Experimental hooks on the logging compiler printed
  each check, its range ids and the verdict, and an IL dump of every block (kit in the IDA folder, not in tools/).
- Rule written into docs/decompiling.md ("The x87 stack", the verdict) and the symptom 2026-11-14-1515. Checked on
  small cases (first-in first-out pairs kept with a repair, a third spilled, a two-arm last read spilled, a
  value defined above another refusing it) and on the M16 draft: every refusal the hooks printed was one of the rules.
- `CCam::Process_M16_1stPerson` (5105c0) matches under /DNONMATCHING: the blend's four statements (the rule predicted
  the spill, try-func confirmed the code), `DEGTORAD(35.0f)` for the near-clip angle (one ulp), and the wheel zoom's
  bracket moved onto the product (TargetFOV loaded first, same bracket count). It stays a draft: undrafting needs three
  Camera.h statics, Pad.h's wheel getter and three includes, which flip 4c27d4, 5f8180 and 51a740; adding 1-6 more
  Android declarations didn't bring all of them back.

**Learned**

- The x87 verdict is about nesting, not weight: priority only decides the order ranges are tried in. At equal priority
  the earlier-defined range goes first, so a later range of higher priority can refuse earlier ones (M16's fRate and
  1 - fRate are spilled because StickBetaOffset, prio 4, is defined above them).
- A use point is a statement end: two arms each reading a value give it two, and the crossing repair needs one.
- Frame: tools/frame-model.py already packs exactly; what it takes as given is the list. The list's tie order among
  equal-size, equal-reference variables is the order each reaches its count in the walk over the blocks' `order regs`
  order, and the x87 verdicts decide which floats are in memory at all (a kept range has no slot; a spilled one gets a
  slot whose references are its store and reloads, and can share a slot, as M16's spill shares `1 - fRate`'s).
  RenderBoatWakes' four slots are such a tie (fWaveZ reaches 3 references in the call block, before the loop test's
  temporaries and the outer latch); BirdyCam's frame can't be read until its code (1879 bytes) lines up.
- 805f40 (RenderWare) is VC6's frame, which C2 13.00.9044 packs by block (no frame hooks): this packer doesn't apply.

**Next**

- Re-tune Camera.cpp's and the pad functions' counts so M16 can leave NONMATCHING (maintainer).
- RenderBoatWakes: find what walks fWaveZ's call block after the outer latch (or merges one of its references).
