# 2026-11-18: hd25, 6513a0 with the plain getters needs three priorities

**Done:** CTaskUtilityLineUpPedWithCar::ProcessPed (6513a0) is still a draft, 1 instruction off (rank-drafts 1/1,
unchanged). I followed hd16's alternative: Android's plain `GetPosition()` at both sites, with the priority found
somewhere else. Nothing natural turned up, so the draft keeps hd16's forms. The measurements are in the draft's notes.

**Learned:**
- Android's two plain getters give 67/64. In the first colouring the water pointer is 9 and the gravity pointer 12,
  against the exception state's tv0 at 13.
- pAnim falls to 30 as well, tied with tv1778, so the old ebx/ebp swap comes back. Each of hd16's address-first forms
  gave pAnim +1 too: pAnim lives through each select's non-null arm block, and those forms remove that block (symptom
  2026-11-18-0245). The route back to the plain getters therefore needs three codeless priorities: water >= 13,
  gravity >= 13 and pAnim >= 31. The other way is tv0 at 9 or below, but s1f found tv0 comes only from code that
  already matches.
- Probes give each pointer its point but take one off pAnim: all three together give 36/36 and 82. The water pointer's
  use block has two ranges, so a probe there gives only +2 (9 -> 11). Its def blocks and the GetRight copy arm it lives
  through are inside the inline getters, so only the use block can be reached from the source.
- None of nine water spellings raised the water pointer without changing the code.
- Seven control-flow spellings of hd16's null arm (gotos both ways, do/while/break, a switch on the test, an empty
  then-arm, a ternary that keeps the pointer) all still store eax. hd22's symptom now lists them.

**Decided:** no match and no new invention. A match from here takes either a codeless range in the water pointer's use
block (two of them), or a way to get the immediate store with hd16's form.

**Next:** look for code that is written twice and merged afterwards in the water block's use (cl gives registers out
before cross-jumping). Or find what the original has in a block pAnim spans that ours lacks.
