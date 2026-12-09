# VC6: a loop bound loses its register to a common-subexpression temp

Family: locals

**Symptom:** in a loop that prints offsets `base + 1 + i * 4`, `base + 2 + i * 4` and `base + 3 + i * 4`, the
original keeps the loop bound (`i < n`) in ebx and works out the first two offsets from the third's counter at each
use (`lea ecx, [ebp-2]`, later `lea edx, [ebp-1]`). Ours keeps the bound on the stack and has a second register for
`+ 2` (`lea ebx, [ebp-1]`, then `lea ecx, [ebx-1]` for `+ 1`). Every spelling of the three offsets compiles the same.

**Why:** VC6 makes `+ 2` a common subexpression of the `+ 3` counter less 1, with `+ 1` taken from it, so the temp has
three references in the loop body. In the first colouring round its priority beats the bound's, it takes the last
callee-saved register the bound could have, and the bound is dropped (sphook's `drop` line, right after the temp's
`pick`). When the temp gets no register, VC6 works its uses out from the counter instead, which is the original's
code. The priority is each reference (`refs` in the block dump, 2 per use) times its block's weight (`ranges` times
the loop depth, as the block line prints it), less the weights of the blocks the range is only live through: in
`_rpD3D9GenerateVertexShader` (75f0b0) the temp has 6 refs in a block of weight 64 (384) and the bound 276, so one
more reference to the bound in that block (+128) gives it the register.

**Try:** compare the two ranges' `node` lines (`prio=`) and the `drop` line in the colour log, then count what each
block adds with pp.py's block dump. A reference in the innermost loop's body is worth the most. If the text gives no
natural one, a volatile read through the bound (`*(volatile const char *)&table[n - 1];`) is the smallest probe; put
it where it moves the fewest instructions (try each place in the body).
