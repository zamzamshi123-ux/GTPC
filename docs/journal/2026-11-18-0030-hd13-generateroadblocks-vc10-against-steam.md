# 2026-11-18: hd13, GenerateRoadBlocks (4629e0): VC10 against Steam's 467280 as the search target (notes only)

**Done:** for `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54), used Steam's 467280 under VC10 as a second oracle to look
for the source shape that puts the outer else's store and the script road block right after the node loop's latch.
I disassembled 467280 and paired it with VC10's draft (hd7's cmp10 walk, now `hd13/p/hv.py`, scored by blocks out of
Steam's order). Then I compiled about 220 CFG-changing variants of the function under VC10 and 38 toy units, and
modelled VC10's layout.

**Learned:**
- **Steam's structure.** Same CFG and bodies as VC10's draft, same three `inc edi; jmp` latch copies, the same
  out-of-line `fstp` stubs and `bSafeToCreate = true` block. No duplicated code, no extra test or jump around the
  chain. The only differences are the chain's place (Steam's blocks 21-25, between the latch and the paired search's
  `cmp NumRoadBlocks; jle`) and a `jmp` over the paired loop's longer pad.
- **VC10's layout is predictable** (docs/symptoms/2026-11-18-0030-*): a reverse postorder that follows each jcc's target
  first, then fall-through successors pulled up behind their blocks. That reproduces VC10's order block for block, on
  the draft and on the one form that moved the chain. Searching the model, Steam's order needs the walk to enter the
  then part before the store at both outer tests (with the then part still their fall-through). Or it needs an edge
  from the store or the script's hot path (Steam's 21-25) into the then part or the loop during the walk, gone later.
  That is the same kind of edge hd9/hd11 found cl 13 needs (the chain reaching the latch at the ordering).
- **Search.** Outer tests in 8 x 8 forms (if-goto, empty statements, nested, `goto N; N:`) with the store after or before
  by goto (128). Fourteen value-context forms (bools, ints, ternaries, `== true`, `&`). The store in both failing arms,
  and flags tested again (8). The store or the script first in the text, by goto (5). The script inside the loop's exit
  with `return`, alone or with a `goto` in (3). The script duplicated, with or without `return`s (4). The else path sent
  through the loop's test with a bound that fails (4). The script or the dynamic part as a `__forceinline` helper with
  early `return`s (4). try/catch, and edges from the chain to the latch (CFG-changing probes). Of the forms that kept
  the CFG, all but one class laid the chain last. The empty-statement `else if` class laid it after the second test,
  never after the latch. Toys showed VC10 ignores text order, `!`, De Morgan, `goto` placement and arm contents
  (stores, calls, loops, null and sign tests) when it picks which successor the walk takes first.
- No form reproduced Steam's layout under VC10, so nothing went to cl 13 (step 3 of the plan never came up).

**Decided:** notes only (the maintainer is on the function at decomp.me). The draft's comment block gets a summary.

**Next:** look for a natural statement whose edge from the store or script block into the dynamic part survives both
compilers' early folding and dies only after their block ordering. Both compilers need the same kind of edge. Or look
for a front-end construct whose successor order differs from its jump sense. The model (`hd13/p/rpo3.py`, `rpo6.py`)
checks a guess in a moment, before any compile.
