# VC6: a float sum search goes line by line in issue order, keeping every class of bytes that agrees so far

Family: floats

**Symptom:** a RenderWare function of many float sums (the skin blends in skind3d9generic.c) is a few dozen bytes off
the SDK object after a per-line search of bracketings, operand orders and term orders, and the greedy search stops at
one line: every form of that line is worse, and so is every form of the line before it.

**Try:**
- **Read why the first differing line is wrong before searching it.** In `_rpD3D9SkinGenericMatrixBlend2Weights`
  (7ca410) the one-bone arm's point y had its `add esi, 12` a node early. VC6's sched log showed a `#611 paren` node
  between the first product's `fld` and `fmul` (the draft had `(matrix0->_21) * originalVertices->x` first), so the
  first `faddp` was ready a cycle late and the free `add` took the gap. The forms with no bracket in the first two
  products issued give the original's order: the bracketed x term written third, `matrix0->_22 * y + matrix0->_23 * z
  + (matrix0->_21 * x) + matrix0->_24`, is still summed first (a tree outranks a bare product) but its paren is no
  longer ahead of the step. Searching only forms with the first two written terms bare got from 136 to 156 bytes
  agreeing at once.
- **Search one line at a time in issue order, and keep every class.** For each line, compile every candidate on each
  kept form, keep those whose bytes agree with the object past the end of that line (the exe's offset of the line's
  last `fstp`), and keep one form (the fewest brackets) per distinct compiled function: forms that compile to the same
  bytes renumber the later temporaries alike. There were only 1 to 5 classes per line, so the chain stays small.
  Scratch scripts: scratchpad/asm18/chain.py (with b2w.py's slots), reduce.py, natorder.py.
- **The candidates per line:** each product in 12 shapes (`a * b`, `(a * b)`, `(a) * b`, `a * (b)`, `(a) * (b)`,
  `((a * b))`, both operand orders), every term order, and each of those with any one operand read through a
  volatile; the line's current text with up to two volatile operands. Four lines of 7ca410 only came out with a
  double bracket `((a * b))` or one round a bracketed leaf (`((matrix0->_11 * originalNormals->x))`): without the
  12-shape set the one-bone normal z had no form at all (86076 forms, 0 past its end).
- **Then minimise:** take out one bracket pair or volatile read at a time while the bytes stay exact, and put each
  line's terms back in source order (column 1 to 4) where that stays exact. In 7ca410 every line went back to source
  order, one volatile came out, and the step order the search had swapped (`originalVertices++` before
  `vertices += stride`) went back too.

7ca410 matched this way, 67 bytes to 0 (FAKEMATCH #2799: about 40 bracket pairs and 9 volatile reads). Background:
[11-16-0224](2026-11-16-0224-vc6-a-blends-normal-test-on-the-wrong-pointer-and-an-inline-index-swap-its-pointer-registers.md)
(the integer code first), [VC6's scheduler](../decompiling.md#vc6s-scheduler) and
[VC6's operand order](../decompiling.md#vc6s-operand-order).
