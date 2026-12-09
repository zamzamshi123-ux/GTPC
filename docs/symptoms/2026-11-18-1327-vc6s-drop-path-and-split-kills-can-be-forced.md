# VC6's drop path and split kills can be forced

Family: tools

**Symptom:** a VC6 draft is close, and forcing priorities with hd35's insert hook stops well short of 0. The
remaining lines are values that a split put in memory where the original keeps them in a register, such as an
if/else chain's arms each storing to the home.

**Try:** two more hooks on a scratch copy of the logging VC6 C2 (hd42, 2026-11-18). Judge only by the stock build
afterwards.
- *The drop path.* At `10743bf5` (`cmp eax, 3; jae`, with `eax` = the size of the set dropped at once), the n-th set
  of the function can be sent to the one-by-one split (`10743bfa`) or the grouping (`10743c3e`), whatever its size
  and the function's block count (`107ad5b8`, under 100 means one by one).
- *The kills of the one-by-one split.* It puts a kill where a region's block has a successor in another region. That
  kill is a call to `1074527d` (a kill tuple, at `1074560f` and `1074563b`), or a bit set on the block's jump (`cmp
  byte [ecx+8], 1Bh`, then `1070194f` at `107455f2` and `10745623`). The return value isn't used at any of the four
  sites, so the n-th kill can be skipped.

The search is a greedy over the n-th set's path, the n-th kill and hd35's priorities, each compile in its own folder
with its own environment. On 759790's if/else form (85 / 40), sending the 17-range drop set (bestOffset, cacheOffset,
trisUsedTemp and others) one by one gives 57 / 22, and 48 / 15 with a later set as well. The zero then stays in ecx
through the pass top and the first EDGEAVAIL pair, as in the exe, which priorities alone never did. Skipping
bestOffset's kills at the exits of the later arms (its kill tuple and the first four jump bits) lets those arms'
definitions count, and the piece over the five arms gets a register: `mov r, K` instead of `mov [esp + S], K`. With
two priorities forced as well that's 45 / 4. What's left is edx where the exe has eax in the arms, the zero's `xor`
one instruction early, and the frame's slots.
