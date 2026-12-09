# 2026-11-15: fold1, the frame, dead stores, more allocator forms and Steam folded; the evidence policy written down

**Done:** 40 long write-ups of 2026-11-13 to 2026-11-15 folded into decompiling.md by hand, each keeping a `Folded into`
line.

- **The stack frame** (10): ties follow `order regs` and reload order, a slot passed twice, references counted
  before cross-jumping, three variables per case, arrays from out-of-order keys, a later EH group freeing a `$T`, and
  VC6's frame being cl 13's with only memory operands counted, and its RWERROR slot sharing.
- New **Dead stores and copies** (8): the two ways a dead store survives (escape, a reader folded late), copy
  propagation's kill sets, a reload at each test being a spilled local, and the demanded-bits pass's `movzx` and
  `imm32` rules. Each says which of its forms are invented text.
- **The register allocator** (14): more VC6 and cl 13 forms that matched (steps per case, result variables, stores
  after the branch, `goto`s to the last return, aggregates, `default:` stores) and the open ones.
- **Dual matches** (8): Steam's arm and case maps, code in both arms, defaults stored first, the ternary `Max` that is
  the re-release's header, and a paragraph on Steam for functions it doesn't map.

**Decided:** decompiling.md's Workarounds section now says what backs a form: Android's text, libGTASA's rows and DWARF
and the exe's own bytes are evidence; Steam's VC10 build is weak evidence that may choose between forms but never removes
or avoids a tag; every invented part is tagged under a cleanup issue; one FAKEMATCH is never traded for another; no
per-file flags; probes are measurements. Two of the folded files (2026-11-14-1654's "Steam is the better witness of
PC's text" and 2026-11-15-1600's "backed by both builds") said more than that; the text that folds them says Steam picks
between forms and a form only Steam backs stays tagged.

**Next:** loops, the inliner and calls, count-fragile functions, the debug info and tools, the 2026-11-07 to 11-12 long
files, then the link pass.
