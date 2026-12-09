# 2026-11-14: idasw, switch lowering and if-conversion read off C2.DLL

**Done:** read cl 13's switch lowering and its if-conversion in an IDA copy of C2.DLL, to see what decides between
`dec al; je`, `test al, al; jne`, `sub al, 0` and `sete`/`sbb`. This was for the last 3 bytes of
`CPopulation::ChooseCivilianOccupation` (612f90). The routines are named in `~/.cache/gtasa-pc/ida/sw/C2.DLL.i64`
(`Switch_*`, `IfConvert_*`, `Jumpopt_OverRule`). To find which pass if-converts, a copy of the logging compiler's C2
had one optimiser call at a time replaced with nops: only the call at 10735760 (1072ed9b) stopped it.

**Learned:**
- The back end chooses everything about a switch. The front end only promotes a bool or char to int, and C2 narrows it
  back to the byte. Fewer than 4 case ranges under /O2 give a compare chain. The chain is a series of subtractions when
  a gap from the previous case (counting from 0) is 1 or 2, or a value outside a signed char has a gap inside one.
  Otherwise it's plain compares. Checked on eleven tiny cases
  ([symptom 1103](../symptoms/2026-11-14-1103-cl13-lowers-a-small-switch-as-a-sub-chain-only-when-a-delta-is-1-or-2.md)).
- Two stages if-convert a select between constants: the select node after the optimiser, and the jump optimiser's
  `over` rule after register allocation. Their conditions are in
  [symptom 1104](../symptoms/2026-11-14-1104-two-stages-if-convert-a-constant-select-and-the-original-escaped-both.md).
  With both turned off, `if (!bTestForUsedOccupations) return 7; return -1;` gives 612f90's original end byte for byte.

**Decided:** 612f90 keeps its switch, 3 bytes off, with a comment saying why no switch can do better. Its line-diff is
unchanged (no hunk at the select's row).

**Next:** find what in the original stopped both stages: a second jump to an arm, or an arm that held more than one
assignment until after register allocation. Neither shows in the end's text as Android has it.
