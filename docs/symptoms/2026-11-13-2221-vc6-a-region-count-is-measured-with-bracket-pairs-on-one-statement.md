# VC6: measure a scheduler region count with k bracket pairs round one right-hand side, and keep the paren count ahead of the commute temporaries at a multiple of 4

Folded into docs/decompiling.md#vc6s-scheduler on 2026-11-14.

Family: order

**Symptom:** a RenderWare (VC6) function has every x87 instruction right, but a few integer instructions sit in the wrong
place among them: pushes for the last call, pointer steps and a loop count's `dec`, or an `fstp st(0)`. The function
also has dot products or sums whose operand order depends on VC6's address temporaries (`[tv<n>+0]` in the `commute`
lines, ranked by n mod 4).

**Seen:** `CameraBuildParallelViewMatrix` (7ef1f0) and `VectorMultPoints` (7ed670), against rwcore.lib's own objects.

**Try:**
1. Measure the count first. Wrap one right-hand side in k bracket pairs (`x = ((((...))));`) for k = 1..12, one compile
   each, and diff against the SDK object. Each pair is one `#611 paren` node (docs/decompiling.md#vc6s-scheduler), and
   usually only one k gives 0: 7ef1f0 needs exactly 8 more nodes (its last region then starts at at.z's copy store), and
   7ed670 needs 12. Read the `sched region` lines (first instruction of each region) to see which instruction must
   start the region.
2. Where the nodes go matters in two ways:
   - Parens ahead of the address temporaries renumber them and turn the `commute` operand order. So put the nodes after
     the last temporary the later statements use, or use a multiple of 4 ahead of them. In 7ef1f0, 8 pairs on any
     statement up to pos.y matched, but 12 (one more paren per product in all four vector macros) was 11 or more
     instructions off.
   - A paren on the first product of a loop body makes the next load wait for it. In 7ed670, imageX's first product had
     to keep a single paren.
3. Then look for a source form that gives that count. 7ef1f0 got it from CameraSync's macros (#2291) in its second half
   and the first half's member brackets repeated there. 7ed670 got it from one more pair per up/at product and two more
   per pos sum (FAKEMATCH #2325).

The same rank reading predicts commute fixes. In 7ee740, plane 0's three products need at.x's rank above corner 4's x,
and corner 4's y at or above at.y, with a tie going to the first argument. Only shifting every temporary by 1 mod 4
meets all three, and one bracket round the first scale's argument (`(-camera->viewOffset.x)`) did it: 9 -> 5 off.
