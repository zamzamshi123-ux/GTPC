# A `return` at the function's end turns round which copies the tail merges keep

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** a `void` function with the same few statements and a `return` in several places (`CWorld::Remove(p); delete
p; return;`), and its last block ending the function with the same statements and no `return`. The original keeps the
later copy of each pair that merges, and the earlier place jumps forward to it (`je` to the copy 0x90 bytes on); ours
keeps the earlier copy of each pair and the later place jumps back (`jne` backwards). Every pair is the wrong way round
at once, the instructions are otherwise the same, and returns in other arms, nested or joined conditions and an else-if
chain move one pair at most. `CCarCtrl::PossiblyRemoveVehicle` (424f80): 926 bytes with Android's structure.

**Try:** give the last block its own `return;` too, though nothing follows it. The block-layout log shows why: the
merge is `tail`, which takes two jumps to the exit label in the order of that label's list of jumps and keeps the
first's copy. Without the last `return` the pairs are taken in source order (`merge tail lines 3420-3421 at@3422 ->
L49568@3361 kept jmp@3363`, the upside-down test's copy going into the fade-out's); with it they're taken the other way
round (`merge tail lines 3359-3360 at@3361 -> L49568@3418 kept jmp@3420`, and `lines 3407-3408 at@3410 -> L42195@3430
kept jmp@3432`), both `swapped=0`. The function matched with that and Android's two separate status `if`s; the draft's
`else if` between them, which had fixed one pair, has to go (the original tests the status again after the first `if`,
with the status in cl across `fnstsw ax`). So when all of a function's merged tails are kept at the wrong end, look at
how the function ends before reordering its arms.
