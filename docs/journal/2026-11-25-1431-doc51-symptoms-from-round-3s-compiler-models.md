# 2026-11-25: symptoms from round 3's compiler models (doc51)

**Done:** I wrote up round 3's compiler research into docs/symptoms: the models that proved FAKEMATCH tags blocked,
or landed them, written as tools for whoever meets the same kind of tag. Seven results, from
`~/.cache/gtasa-pc/fm/<name>-result.txt`:

- vcv (no PR): VC6's aliasing and re-read model. Four files: VC6 has no type-based aliasing; a re-read forced by
  aliasing keeps its address temporary, so only `volatile` gives a new rank; a bracket or cast round a bare `[p+0]`
  read is folded before the late sort, so its rank is the pointer's symbol number mod 8; an inlined
  `RwFastRealToUInt32` is an `__asm` block and acts as a call for memory and the x87 stack. They cover #2668, #2715,
  #2762, #2799 and #3024. A fifth file says #2726 is cl 13, not VC6: its per-row re-read is natural aliasing, and its
  volatile buys the zero constant's register.
- cfa (no PR): cl 13's code-less test classes L, V and T. Four files: what each class reaches (inliner frequency,
  locals numbering, the RPO layout, value numbering), with the six proofs (#2303, #3175, #2739, #2740, #2748, #2820);
  no class changes register priority; the class-swap probe and its 12 predictions; a split member is numbered at its
  first direct read.
- cfb (#4129): a register parameter's home slot follows the loop that holds its first IL reference; a loop's exit flow
  is split evenly over its exits; the switch on a byte read once (the part of #2781 that landed).
- sch (#4127, which wrote its own cl 13 file): VC6's CameraSync count needs a paren node between each product's `fmul`
  and its store, so #2291 is blocked; #2751 is a numbering tag, not a scheduler one.
- c2b (no PR): late `tvN = 32 * P + L`, the construct table, and the four numbering tags (#2730's wobble-seed lead,
  #2881, #2721, #2735). A second file says #2970's probe moves no number and ends an x87 stack carry instead.
  *Note (doc52):* that second file was wrong and has been replaced. lds (#4139) found the probe moves the CRect's `$T`s
  (1061-1067 against 1029-1035) by winning pool 1024 for the early class; there's no carry
  ([11-25-1543](../symptoms/2026-11-25-1543-printmaps-probe-moves-the-crects-t-numbers-as-its-early-temporary-wins-pool-1024-from-the-locals-so-read-the-t-numbers-before-calling-a-probe-no-numbering.md)).
- c2a (no PR): the identity replay of C2's pools, and the three count pads it proves blocked (#2101, #2104, #2671).
- hdr (#4131): an object's `.rdata` copies of a header's static const aggregates keep their order under ld and LINK
  alike (#4010), and the #3258 lead (a precompiled inline expands into a recursive caller).

vch (#4126) wrote its own symptom and journal, so it isn't repeated here.

Corrected or extended: 11-20-0230 (cfa's swap sorts #2739's first block and #2748 under locals numbering, not late value
numbers), 11-15-2350 and 11-15-2109 (counting late temporaries needs a variable flag; `if (0)` still numbers members),
decompiling.md's dead-flag sentence in the late temporaries' section (the same qualifier), 11-16-0327 (why the flag
grows the frame; a `for` whose increment recomputes the test is rotated), 11-24-1445 (inl2's frequencies are the
inliner's only, and #2820/#3175 by class), 11-21-0652 and 11-20-0330 (what can't renumber a VC6 rank).

No doc treated inl2's 50/50 frequencies as register weights outright. decompiling.md's register allocator section
already gives `1 << loop depth`, so the new file states the difference, and inl2's file now points at it.

Every line cite of our source was read on main a6a3dcc0c (the branch merged with #4131). replay.cpp's #2781 comment is
at 2119 after #4129. libGTASA's evidence (#2820's rows and DWARF, #2671's vtab type) is marked as libGTASA's. Nothing
cites an Android or libGTASA line by number.

**Learned:**

- Two models disagree on one point. c2b reads `if (0)` and a `const bool` block as adding no IL, as they add no symbol
  and no temporary. But cfa's l3.cpp shows their reads still number split members first, and #2739's and #2748's
  blocks still match as `if (0)`. The files say both: no new symbol, but the first-reference order still counts.
- Several tag comments in src/ now give an out-of-date mechanism: #2726's ("keeps pixels in its slot") and #2970's
  ("the test's and the CRect's last `$T`s"). A docs pass doesn't touch src/, so the symptom files say so.
  *Note (doc52):* #2970's comment was right after all, and vcf (#4138) and lds (#4139) rewrote both comments with the
  measured mechanisms.

**Next:** #3024's frame target (cp below edge1/edge2, cp.y homed), #2668's tree-shaped `dst[3]` lead, #2730's wobble
seeds without losing the mask fold, and #2970's x87 carry. Any of them could land a form. The `$T` and slot comments
in d3d9raster.c and Frontend.cpp can be fixed when someone next edits those functions.
