# 2026-11-18: CTaskComplexKillCriminal::CreateFirstSubTask loses its goto (FAKEMATCH #2787)

**Done:** 68dc60 still matches without the `goto ReturnNull`. The else arm sets `bProbabilityOfChase = 1` and one
`if (bProbabilityOfChase != 0) return NULL;` follows the if/else. That is Android's single return, written with the
DWARF's local. The dead model-index store's stand-in is now one invented statement,
`uint16 mi = m_pCriminal->m_nModelIndex; bProbabilityOfChase = 1; if (mi == 0) bProbabilityOfChase = 1;`, where the
false `bDebug` flag's block was. #2787 stays open for that stand-in. This continues the attempt that stopped at a usage
limit on 2026-11-17, which found the form but didn't use it.

**Learned** (symptom 2026-11-17-2337, rerun here): a uint16 local tested to pick between equal values keeps the store,
whether the test is an if/else, `mi == 0` or `mi > 100`. As an `int32` it's a `movzx` (1430 bytes off), and unused it's
dropped (1405 off). The goto had only been needed because the else arm returned by itself.

**Next:** what the original had in place of the local is still unknown. The other dead stores in 604500's family
(docs/decompiling.md#dead-stores-and-copies) might take the same uint16 form.
