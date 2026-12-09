# VC6: an explicit goto to the join decides which arm's copy cross-jumping keeps

Family: flow

**Symptom:** two arms of an if/else chain end in the same call and tail (`push edi; call X; add esp, 4; test eax,
eax; je ...; mov esi, C`). The exe's first arm keeps its `push edi` and jumps into the second arm's call. Ours
does it the other way round: the second arm pushes and jumps into the first arm's call. Or, with a `goto` into the
second arm's check (#3023's form), the push sits after the label, so the first arm jumps before it pushes.

**Try:** write both arms out in full and end the first one with an explicit `goto` to a label on the statement after
the chain. VC6's cross-jumping stops at the argument push, so each arm keeps its own push. Which copy of the tail it
keeps depends on how the arms reach the join:
- natural chain, both arms jump to the join: the later arm jumps into the earlier arm's copy;
- one arm falls through to the join (it is laid out last): the other arm jumps into that arm's copy;
- the earlier arm ends in an explicit `goto` to the join: the earlier arm jumps into the later arm's copy, and the
  layout doesn't change.

In 81f360's RGB cube map, `goto join888;` at the end of the R8G8B8 arm gives the exe's `mov edi, 14h; push edi; jmp`
(9 → 8 instructions off, the rest unchanged). A goto into the second arm's check only gives the push after the
label, and an empty labelled statement at the end of the second arm folds away.
