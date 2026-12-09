# One more used local moves a later loop's temporaries as far as one bracket pair, so natural locals pay a bracket pad only one for one

Family: locals

**Symptom:** a function matches only with tagged bracket pairs (or other pad nodes) that renumber a later loop's C2
temporaries. Under aud44's rule, used locals pay a pad only if each is one a person would write. You want to know
how many natural locals the pad is worth.

**Try:** measure what one used local does to the number that decides the operand order, with a logging compile. In
`CShadows::CastShadowEntityXY` (#2735) the copy loop's `add tv _pOurBunch` has to put the C2 temporary first: its
number mod 1024 has to be at least 255, or the number at most 8191. pd3 measured on d759925c4:

- with #2735's four bracket pairs, tv8447 (rank 3fc0) against `pOurBunch$508` (3f80): matches;
- with no pairs and one `const float Dist = pToList[C].x * normal.x + pToList[C].y * normal.y - NormOffSet;` used
  in the plane loop, tv8239 (0bc0) against `$509` (3fa0).

Each extra used local moves pOurBunch's number by 1 and the loop's temporary by about +52, the same as one bracket
pair. So the payment would take about one natural local per pair, five here, and that many single-use locals is the
same pad again. The natural plane-loop forms pd3 measured either miss by a byte (Dist, Height, Dot2D, the function's
own Distance: 1 byte at +129a) or turn the plane product round (two locals: 5 bytes at +119f).

Hoisting a repeated inline getter into a local or a reference is no payment either. In cl 13 it changes the code,
because the stores in between stop CSE from merging the repeated calls, so the local isn't code-neutral. The transform
loop's matrix as `CMatrix &` or `const CVector &Right` moved the temporary to 9635, which would order right, but the
code changed (0x176b and 0x173c bytes). `CCarCtrl::PickNextNodeToFollowPath`'s hoisted link pointers (#2104) did the
same. The tags stay. Logs: `~/.cache/gtasa-pc/fm/pd3/lc/sh_dh.log`, `~/.cache/gtasa-pc/fm/pd3/kit/lcv.py`.
