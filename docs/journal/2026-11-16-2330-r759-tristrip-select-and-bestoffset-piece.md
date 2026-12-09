# 2026-11-16: r759, TriStripStripTris (759790): the SDK's select and why bestOffset has no register (draft, notes)

**Done.** Notes only; the draft's code is #2941's (176 raw / 38 masked against rpworld.lib's bameshop.obj, which has
the exe's bytes). Compiled with the logging VC6 and ida/vc6spill's sphook.

- The SDK's text for the select, `if (preprocess) currentAttempt = 0; else currentAttempt = 3;`, at the top of the
  pass gives the SDK object's neg/sbb/and/add in ebp and its store to [esp+34h] (the slot it later reuses for
  bestOffset), but 301 raw / 61 masked: the zero loses its register, and the first if's four `->used` loads keep
  registers where the SDK object folds them into `cmp [r+18h], ecx` / `cmp [r+18h], 0`. Not kept.
  `bestOffset = 0;` at the top (Android's text) is removed as dead; `?:` is hoisted (432); arms that set
  cacheOffset followed by `bestOffset = cacheOffset;` keep the arms in memory (224).
- bestOffset: its whole range (weight 48) is dropped in pass 9 when currentAttempt takes ebp, its last free register.
  In the split, the piece over the five arms and the join counts a def only in the first arm; the other four show
  `uses ... refs=0` in the log, so the piece's weight is 4 + 4 - 20 = -12 and it goes to memory. The SDK object's
  eax piece needs those four defs counted.
- Log reading: in ComputePrioritiesAndWeights (10707a0b) a `uses` line's refs is the block's summed reference cost
  (field +24h); a store to the home (613) or a zero-cost def marks the range as used in the block (so it gets a
  `uses` line) without adding to refs, which is why such blocks print `refs=0`.

**Next:** find what makes VC6's split cost the four other arms' defs at zero (vc6split_Rewrite, 10744e94, tests the
operand's flags at +11h and the low nibble of +10h before giving a reference its own piece). Kit:
.wt/r759/build/r759 (r.py, pv.py piece dump, fn.sh, variants in v/).
