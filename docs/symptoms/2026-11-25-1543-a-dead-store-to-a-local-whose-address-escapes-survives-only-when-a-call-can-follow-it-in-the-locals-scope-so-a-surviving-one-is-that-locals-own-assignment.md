# A dead store to a local whose address escapes survives only when a call can follow it in the local's scope, so a surviving one is that local's own assignment

Family: locals

**Symptom:** the original stores a value into a stack slot and never reads it back (`mov ecx, [esi+480h]; mov
[esp+30h], ecx`), libGTASA's rows and Android's text have no such store, and the form that matches looks like an
invented dead store. CPedStuckChecker::TestPedStuck (602c00, #1067) stores the player data into pEntity's slot.

**Try:** decide whose store it is from cl 13's rules for escaped locals. esc (#4136, 2026-11-25; logging cl 13
compiles of `~/.cache/gtasa-pc/fm/esc/s1.cpp` and `s2.cpp`, kit `fm/esc/kit`) measured:

- **Its slot.** An escaped local (its address passed as `T *` or `T &`, or bound to a reference) is live across its
  whole declaring block in the frame packer: before its first reference, after its last, and through nested blocks.
  Only a local of a sibling block (neither block holds the other) or a dead argument's slot can share its slot. In s2,
  a sibling block before the local's first use and one after its last use both took a dead argument's slot, never the
  local's; a block nested in the local's, after its last use, got its own slot. In TestPedStuck all 22 other frame
  variables list pEntity as live with them. This extends [the stack frame](../decompiling.md#the-stack-frame)'s "live
  with everything else in its block".
- **Its dead stores.** cl 13 treats an escaped local as readable by calls only, not by loads through other pointers,
  and its life ends at its block's end. So a store nothing reads is kept exactly when a call can follow it before the
  block ends:

  | s1, `pEntity = (E *)p->pd;`, never read | Result |
  |---|---|
  | pEntity at function scope, calls after the if/else chain | kept |
  | pEntity in the block (Android's scope), calls only after the block | dropped |
  | the same, with one call inside the block after the chain | kept |
  | a local whose address doesn't escape | dropped |

  s2 agrees: only loads and stores through other pointers after it, dropped; a call after it, kept; a call only in the
  sibling arm, dropped; the store through a `T *&` alias with a call after, kept.
- **Its frame.** A kept store is one more reference, which moves a slot only in a sorted frame (over 128 bytes) when
  the key crosses a neighbour's. TestPedStuck's frame is 148 bytes; pEntity's key is 1250 with the store and 1000
  without, between 500 and 2250 either way. The store's whole effect is its two instructions and the register they use.

So a dead store that survives in an escaped local's slot is that local's own assignment (or one through a reference to
it), and the local's scope reaches a later call. In TestPedStuck that is `pEntity = (CEntity *)pPed->GetPlayerData();`
at function scope (PedIntelligence.cpp:217-222), with GetEventOfType after it in its scope (PedIntelligence.cpp:294).
Mobile shows nothing because clang drops the same dead store at the lifetime's end, so Android's text and libGTASA's
rows are no evidence against it. libGTASA's DWARF puts pEntity in the else block, which is the scope (s1's second row)
where cl 13 would drop the store.

mrl (2026-11-25, no PR; `~/.cache/gtasa-pc/fm/mrl/kit/d1.cpp`) re-tested the rule on its own shapes (an `E *&`
out-parameter, the store under `if (k)`) and it holds: a call after it, a conditional call later in the block, an
escape through `E **` or a call as the return expression keep it; arithmetic and a store through another pointer, a
call only after the block or only in the other arm drop it; of two stores in a row with a call after, only the second
is kept. libGTASA's location list for pEntity is neutral: the stand-for-jump arm branches to the block's end with no
call, so clang drops the store there, and a deleted store can't be told from none.

**Issues:** #1067 resolved (the tag became a note with this proof, #4136; flagged for the maintainer: if a dead store
reads as steering, the tag goes back with the proof).
