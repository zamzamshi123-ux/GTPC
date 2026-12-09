# 2026-11-17: hd9, GenerateRoadBlocks (4629e0): EH scopes, and the passes between the ordering and `order regs` (notes only)

**Done:** for `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54), took the two angles nobody had tried.
- **EH scopes.** Read the DWARF's locals and blocks and the function's EH tables. Compiled four scope probes with hd7's
  evaluators (cl 13 and VC10).
- **Folding after the ordering.** Added hooks of the `order il` kind to a scratch copy of `tools/patch-c2.py`, which
  print the label order before every pass from the reverse postorder (`10735cd3`) to `order regs`. Mapped which pass
  changes or folds what. Then tried the brief's construct classes and a few built from the walk's rules (about 20 texts).

**Learned:**
- **EH.** libGTASA declares every local at function scope (lines 150-159). Only Reservation (225) and Center (307) are in
  lexical blocks, and NumCarsGenerated has no location. The PC function's unwind map (`_eh_frames_4629e0`) has two
  entries, both `CMatrix` destructors: the constructors are at the top and both destructors at the end. So no other
  destructible object existed, and the matrices lived for the whole function. `CColPoint` has no destructor:
  TestColPoint in the line-of-sight block gives the same bytes. OurMat and OurMat2 moved into the then-arm, OurMat2 into
  the Width arm, or a third CMatrix in the else arm: the bodies change, and the store stays 6 or 7 blocks from the end.
- **The passes** (docs/symptoms/2026-11-17-2125-*). After the reverse postorder come `1070be63`, `1070bd12`, `1070ce76`
  (the loop pass), `10735b8a`, `10714bd5` and `10714b03`, then `107355ee`, `1072d87e`, `1071c3bd` and `1071c796`.
  - Only the loop pass, `107355ee` and `1071c796` (the edge blocks) changed an order here.
  - `107355ee` holds the threading (`retarget known`), the folding of a local tested against a constant it was just set
    to, if-conversion stage 1, and a second run of the loop pass.
  - `1071c3bd` runs the loop pass a third time.
  - `if (0)`, a repeated compare and code after `continue` are gone before the reverse postorder.
- **What moved the walk.** For the store to come right after the Width arm at the reverse postorder, the outer tests'
  first target has to lead into the then-arm before the store, and the Width arm has to reach the store itself. An
  invented `Probe` flag did both (the form is in the symptom): for the first time on the real text, the store lay right
  after the Width arm at the reverse postorder. Each run of the loop pass then moves it after the loop, because it doesn't
  go back into the loop.
  - An extra `if (Probe) goto LATCH;` after the store keeps it in place through the first run.
  - Once the tests fold in `107355ee`, that pass's own run of the loop pass moves the store out again.
  - A `goto` into the loop keeps the store after the Width arm all the way to the final layout, but it changes the loop's
    code (15 of 49 blocks paired).

  None of these keep the original's CFG and bodies. VC10 lays the store last for all of them except the two whose
  `Probe` test stays in the code. Those put it at block 20 or 21, Steam's place, with the extra test still there.
- **What follows.** The original's chain sits inside the node loop's span with no edge back into the loop. So at the
  third run of the loop pass, it either still had a way back into the loop, removed only after `order regs`, or it
  wasn't there and the late pull put it there (rb1's jump-only J). A J reached only from the outer tests inside that
  span has the same problem.

**Decided:** notes only, nothing kept in the code (#54's draft is unchanged; the maintainer is on it by hand). The
scratch patcher (`hd9/c2/patch-c2x.py`, `EXTRA_ORDERS`), its C2 copy, `lg.sh`, `summ.py`, `ord.py` and the probe texts
(`hd9/v`) are in the scratchpad.

**Next:** find what can take away a block's edge back into a loop after `1071c3bd`'s run of the loop pass: register
allocation, or the jump optimiser's `flags`, `over` and dead-code rules after `order regs`. Or read the loop detection
behind `1070ce76` (the blocks' `+9Ch` loop lists, `1070caf5`) to see whether some block there counts as in the loop
without reaching the latch.
