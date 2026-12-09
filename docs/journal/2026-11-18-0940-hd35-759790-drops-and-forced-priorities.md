# 2026-11-18: hd35, 759790: the drops and the priorities forced (notes only)

**Done:** `_TriStripStripTris` (759790, #346) is still a draft at 88 / 36. I built hooks for VC6's allocator in a
scratch copy of the logging VC6 C2:
- a hook on the sorted insert (10708a6e) that forces a range's priority, by its number and by which insert of it
  it is;
- logs of each set of ranges dropped at once (10743bda), the one-by-one split (107453f8), the region growth
  (10745670, with the block's lines and its result) and the kills it makes (1074527d).

I ran them on the pass-top if/else form (85 / 40), with a greedy search over every insert's forced priority. The
draft's notes have the numbers.

**Learned:**
- currentAttempt drops with 10 other ranges: bestSize, tv1241, tv1251, tv1259, tv1293, tv1301 and some zeros.
  bestOffset drops a round later, with 16 others. The zero drops in the first set, of 15.
- All three go through the grouping. The one-by-one path and its region growth run 8 times, never for them, so
  hd34's 10745670 doesn't decide them in this form.
- Forcing priorities gets to 70 / 25, not 0. The two moves that help both put a range last: tv1243 (the head's
  address) in round one, and tv1251's piece in the 17-range drop. No other single move helped: none at +-5000,
  +-60 or +-8.
- Where the exe keeps the zero in ecx, all of the zero's pieces have weight 0 or less, so no colouring order gives
  it a register there. So the theory that a priority or a tie decides it is incomplete. What's missing is the zero's
  piece over the pass top, which comes from the split and the zero's references (symptom 2026-11-18-0940).

**Decided:** notes only. Nothing the hooks gave was applied, as none of it reaches 0.

**Next:** the zero's references in the IL from the pass top to the first EDGEAVAIL pair, where the exe has
`xor ecx, ecx` and compares against it. Find what source gives those blocks a reference to the zero. The hooks are
in hd35's scratch folder (`c6/hook6.py`, `c6/grow6.py`, `greedy6.py`, `drops.py`, `trace6.py`).
