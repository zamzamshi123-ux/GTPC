# 2026-11-18: hd51, 6513a0: the merged null tests (notes only)

**Done:** `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0, #256) is still a draft, 1 instruction off (GetRight's
null-arm `mov [esp + 28h], eax` where the original has the immediate 0). I looked for the pass that merges the
water select's and GetRight's `m_pMat` tests. I also looked for a source order that gives the immediate with the tests
still merged. I compiled about 80 small cases of the water block with the game's headers, ran the logging cl for blocks and
priorities, and ran it on the unit itself.

**Learned:**
- The merge happens after register allocation, in the jump optimiser's `thread`, `flags` and `pull`. It isn't IL
  threading: ProcessPed's only `retarget known` lines are at 1780 and 2080. Android's plain getter is merged the
  same way, after an `over`.
- The store follows the select's IL shape. A triangle (the pointer set before the test, only the null arm in the
  `if`) gives eax and the water pointer prio 13. An if/else gives the immediate and prio 9. This held in every
  spelling tried (symptom 2026-11-18-1756). So hd22's coupling holds whatever is done to the select or the test.
- A `?:` of two CVector temporaries, with the pointer's null assignment in its null arm, stores the immediate. It
  makes a second temporary, though, and isn't the original's code.
- libGTASA's rows for 2435 are in source order (GetHeightAboveRoad's call before GetRight's test), so they don't
  back any reordering.

**Decided:** notes only, in the draft's notes block. Nothing to tag, as nothing matched.

**Next:** the water select is most likely Android's if/else (the immediate). Its 13 has to come from a range
somewhere else, as hd22 and hd35 said. Spelling the select can't supply it.
