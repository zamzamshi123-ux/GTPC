# VC6: a dropped range keeps a register in only one else-if arm per join

Family: locals

**Symptom:** as in 2026-11-17-0732 and 2026-11-17-1325: a variable set in every arm of an `if / else if / else`
chain keeps a register in the first arm only. The other arms store straight to its home, and after the drop the
colour log prints `uses ... refs=0` for those arms. Seen on `TriStripStripTris` (759790), bestOffset's five arms.

**Cause:** an opcode-27 kill tuple carrying the variable sits after the def in each later arm (on the arm's exit).
The piece builder then doesn't count those defs, so the piece's weight falls below zero. These kills come from two
places, depending on how many ranges drop together:
- **3 or more ranges** (the grouping, 2026-11-17-0732): each arm opens a block group of its own when its preds
  (the test blocks) aren't region blocks. The join takes the first arm's group, so arms 2 to 5 get kills at their
  exits.
- **2 or fewer** (the one-by-one path, 107453f8; this corrects 2026-11-17-1325's "no kill at any arm"): VC6 grows
  regions forward along successors, starting from each block in block order where the range is live, while one
  register stays free for it (10745670). When a block's successor already belongs to a region, that block gets a
  kill holding only this range at its exit, made by 1074527d. The arms come before the join in block order, so the
  first arm's region takes in the join, and every later arm then starts a region of its own and gets a kill.
  1325's check missed these because its hook only watched 10744000, which makes the kills that hold a whole set.

**The piece builder's masks** (they correct 2026-11-16's r80d reading, "only a use leaves a value in a register"):
VC6 walks each block backward. The exit-segment mask (+2Ch) is every reference from the last def or kill to the
end of the block, the last def included. The upward-use mask (+30h) is set when the block's first reference is a
use, and the kill mask (+34h) when the block holds a def or a kill. Anticipation runs backward, as a union over
successors: in = upward use | (out & ~kill). Availability then runs forward, as a union over predecessors:
in = anticipated in & any pred out; out = anticipated out & (exit refs | (in & ~kill)). So a def DOES leave the
value in a register, if the value is used later on some path, unless a kill follows it in the block. That is the
whole difference between arm 1 and arms 2 to 5 here.

**Consequence:** in the one-by-one path, at most ONE arm per join can keep a range in a register, unless the range
is live INTO the arms from one region that grows forward through the tests, meaning some path through the tests
reads the variable before setting it. In the grouped path, the arms share a group only when their preds are grouped
region blocks, so another range in the same drop has to be live in the test blocks. The SDK object's
`mov eax, K; jmp` arms point to the grouped case, where currentAttempt (which the SDK keeps in ebp through the first
two tests) drops in the same round as bestOffset. When the zero arms are left empty and `bestOffset = 0;` comes
ahead of the tests, bestOffset does drop in one round with currentAttempt and bestSize (12 ranges), but the test
blocks get group-boundary kills of their own (85 to 90 masked).

**Try:** when a variable keeps a register in only one arm of a chain, log the kill tuples per region block (a hook
at 107443fe that prints each block's masks and its tuples). Kills at the later arms' exits mean that this rule
applies, and that the lever is an earlier pick or a different drop set, not the chain's form.
