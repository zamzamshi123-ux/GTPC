# 2026-11-17: hd14, GenerateRoadBlocks (4629e0): edges that die after `order regs` (notes only)

**Done:** for `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54), read the two late rules hd11 named, `flags`
(`1075679e`) and `over` (`10753a67`), and the code around them. Then I tried dead re-tests that only those rules could
remove: about 15 texts of the real function with hd11's hooked C2 (orders at every loop-pass run, `order regs` and the
final layout), hd2's no-jump-optimiser copy for the code at `order regs`, hd3's ev.py and hd13's VC10 pairing.
I also wrote three toy units and surveyed seven other game units for where `flags` fires.

**Learned** (docs/symptoms/2026-11-17-2352-*):
- **`flags`** decides a jcc whose target's first real instruction is a jcc, from the two condition codes alone, and
  never asks which compare set the flags. **`over`** is a one-instruction diamond fold. Of the jumps that reach a bare jcc
  after `order regs`, the ones I saw were all made by `thread`, which skips code at a jump's target that repeats the
  code before the jump. In carai, `flags` fires on bitfield re-tests (`GetIsLawEnforcer()`) that `retarget known`
  doesn't fold.
- **The early folds** take every natural re-test before the third loop pass (`1071c3bd`). That covers a register, a
  pointer, a merged `bool`, and a plain member at the else head or the script block. One that may alias the store
  stays forever.
- **Volatile probes** (invented): a volatile re-read of `m_nChanceOnRoadBlock` heading the else arm compiles to the
  outer test's own `cmp`, lies right after the Width arm through `order regs`, and is removed by `thread` and `flags`.
  But the `je` lands on the store itself, so the block dies whole and nothing is pulled. Keeping the store in the loop
  through a volatile re-test at the script block gave the original's block order at last (one block out). The pull
  brought the script block up behind the store. But that re-test stays, and the store path gets a register fixup.
  VC10 keeps every such re-test, so its CFG changes.

**Decided:** notes only (the maintainer is on the function at decomp.me). No variant goes in the code. The draft's
comment block gets the summary. Probes, toys and the two scripts (`mk.py`, `sm.py`, `lg.sh`) are in scratchpad/hd14.

**Next:** the order is reachable on the real text once the store stays in the node loop through `1071c3bd` with an
edge that dies later. What's missing is a re-test that cl 13 doesn't fold early and that repeats the code of the test
before it (so `thread` can skip it). In this function that means a bitfield or a volatile read, and neither is in the
source. Look for a construct whose test cl 13 handles the way it handles bitfields, or settle on the FAKEMATCH form.
