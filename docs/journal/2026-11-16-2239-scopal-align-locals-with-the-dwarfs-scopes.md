# 2026-11-16: scopal: matched functions' locals moved to libGTASA's DWARF scopes

**Done:** took fscope's (#2939) list of matched functions whose locals sit in another scope than libGTASA's DWARF gives
them, and moved them there wherever the bytes stay exact. All 27 functions touched still match.

- Aligned (backed, no tag): 43f1f0, 43fdb0, 470a90, 493900, 546ed0, 583670, 585b20, 5fc9b0, 5fce80, 5fd330, 613180,
  613d60, 659990, 68c3c0, 69a620, 69b860, 6a1460 (the two CVectors), 6b5990, 6b7f90, 6eb810, 707ca0, 70a040 (all but
  Xaxis), 70bda0. Most needed the enclosing test written as an early return (or an `else` that returns) rather than the
  declaration alone moved to the top.
- Tagged under #2933 (the DWARF's scope isn't exact): 493e30 vecSearchLightSource (15 bytes), 563500/5635c0/565450 Diff
  (62/63/65; the old untagged #949 notes), 70a040 Xaxis's block (792, the frame).
- Not moved: 6175d0 (libGTASA has no code in the block, so its DWARF scope is no evidence), 69a530 (the DWARF lists
  another set of locals), 6a1460's i and bMovedStuff (1764 bytes and 30 of the file's functions).

**Learned:** the rows' columns give each statement's indentation (a tab counts one), which settles early returns; see the
symptom 2026-11-16-2239. A form fscope measured as "breaks at the DWARF's scope" was usually the hoist, not the scope.

**Next:** the rest of nearmiss/fscope-scanall.txt (about 50 functions, Camera.cpp's included) the same way; the per-site
record is nearmiss/scopal.txt.
