# 2026-11-17: hd5, GenerateRoadBlocks (4629e0): what runs after the ordering (notes only)

**Done:** for `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54), followed hd3's conclusion that the original needs code
that exists at `order regs` and is gone from the final CFG.
- Read C2's back end (`107bb222`) between `order regs` and the late pass to list the passes there and the rules that can
  change a jump.
- Tried the late-folding constructs by hand with hd3's evaluator (ev.py, retargeted to this worktree), and checked
  each in the NOLAYOUT logging compile's `order il` and `order regs` lines.
- Added 11 values for them to hd3's permuter (`wtail` in gen.py) and ran a grid of them against the loop, paired-search
  and Width forms.

**Learned:**
- After `order regs` (the call to `1075a093`) come `107590a8`, `1070c094`, `1075632d(0)` (the jump optimiser without
  cross-jumps), `10758484` (the peepholes) and `10756f7a`. Then `10756ee4` runs `1075632d(1)` (cross-jumps on), the late
  pass `10761e35`, `1070bedb` (labels at the same place) and `10761bf4` (labels nothing jumps to).
- Every jump that gets a new label goes through `10707aa3`. After the ordering its callers are `skip`, `flags`, `thread`,
  `over`, `same`, `swap`, `invert`, `twin` and the merges. All but the merges and `twin` only shorten a path. `over` also
  folds a one-instruction diamond, and the optimiser deletes dead code.
- So a block the outer tests reach at the late pass was already reachable from them at the reverse postorder. Their
  `je` is walked first there, so all of it is laid last. The only exception is a copy kept by a merge, which would need
  a live store copy on the Width arm's path, and no rule removes a live edge. hd3's "code at the ordering, gone later" has
  nothing in this compiler to make it (docs/symptoms/2026-11-17-1850-*).
- By hand, each of these gave the draft's order or another final CFG:
  - the outer test's bool, a value merged from both arms, or a local copied from a constant, tested again at the Width
    arm's end with a `goto` to the store or with a store copy;
  - a `switch` on that bool;
  - the arm in a loop that runs once;
  - the loop bound tested again;
  - the else arm `goto`ing into a shared test at the body's end.

  Every one of these tests is in `order il` and gone by `order regs`, or still in the final code.
- The grid (the 15 `wtail` values against the 5 loop forms, the 2 paired-search exits and the 6 Width forms) gave
  320 distinct texts, all compiled. 92 kept the original's CFG and bodies, every one with the draft's pre-layout order,
  and none had a block from the outer tests after the Width arm. Each late-folding value gives the same as `none` where
  the other knobs allow it; where they don't, it is the other knob (the flag exit, a loop form) that changes the CFG.
- libGTASA has nothing new to back such a construct: the DWARF's locals are the draft's (Reservation and Center in
  their blocks, no flag), and the rows were read already (dec12, hd2).

**Decided:** notes only, nothing kept in the code. The extended gen.py is in the scratchpad (`hd5/t`), with the grid's
log (`hd5/logs-grid.jsonl`).

**Next:** the search over source forms and late-folding constructs is done. If someone takes this up again, the
question to check is whether the original was laid out by this pipeline at all: for example, whether the store reached
`order regs` through the loop pass from inside a loop span. Nothing found so far says it did.
