# VC10 lays blocks in a target-first reverse postorder and pulls each fall-through up behind its block

Family: flow

**Symptom:** VC10's block order (for a dual match against Steam, or as a second oracle beside cl 13) differs from
Steam's, and no spelling, text order, flag or goto moves it.

**Try:** predict VC10's order instead of guessing. Take the function's CFG (from VC10's object or Steam's exe) and
walk it depth first from the entry, following each conditional jump's target before its fall-through. Reverse the
postorder. Then lay the blocks out in that order, and behind each block placed pull its fall-through successor if it
isn't placed yet, then that block's, and so on. On `CRoadBlocks::GenerateRoadBlocks` (`4629e0`, Steam's `467280`) this
gives VC10's order block for block on the draft. It also gives the order of the one variant that moved anything (`if
(!A) ; else if (!B) ; else goto DYN;`, which flips the second test's sense and lays the else chain right after it). So
a difference against Steam's order means the reverse postorder was different. You can then search the model, which
takes a moment, for what would make Steam's order: flipped senses, extra edges present during the walk and removed
later, or blocks inserted.

For 4629e0 Steam's order comes out only if the walk enters the then part before the store at both outer tests while
the then part stays their fall-through, or if one extra edge leaves the store or the script road block's hot path for
the then part or the node loop. Any of 170 such single edges works. An extra edge into the chain from inside the loop
does nothing, because the outer test's `je` reaches the store first anyway. VC10 normalised every source form tried
before that walk: text order, `goto`s, empty statements, flags tested again, `__forceinline` helpers with `return`s, and
arm contents (stores, calls, loops, null and sign tests: toy units always laid the then arm first). So the source
difference must survive the front end and the early folding. The model is in the scratchpad as `hd13/p/rpo3.py`
(and `rpo6.py` for the extra-edge search).
