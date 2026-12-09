# 2026-11-16: LineUpPedWithCar::ProcessPed's blend as libGTASA has it, and what's left past the tie (dB)

**Done**
- Scanned the three free game drafts (6513a0 `CTaskUtilityLineUpPedWithCar::ProcessPed`, 457410 `CPickup::Update`,
  42de80 `CCarCtrl::PickNextNodeRandomly`) against libGTASA's DWARF (locals, inlined call lines) and its line table with
  columns, looking for the pass-18 levers: an operator inlined on a line our text splits, missing or no-location locals,
  getters, global load rows. Two leads came up, 6513a0's blend line and 457410's ModelIndex local, and both were tried;
  42de80 showed nothing new.
- 6513a0: the heading blend's `vecOffset = vecOffset - m_vInitialBlendVector * fBlendDelta;` is now one statement.
  libGTASA inlines CVector's `operator*` and `operator-` both at 2597, whose row sits at the `=` of vecOffset's assignment
  (column 13), and `vecDiffToBlend` (2576) has no location, so it's declared and not used. Same bytes as Android's two
  lines (143 instructions off in a sequence diff of `try-func --diff`, 128 with registers masked).
- Measured with the logging compiler (pAnim and tv1778 prio) and try-func. pAnim and tv1778 are still tied at 30 (orders
  132 and 410). A probe (`gIdaProbe++;` after t in the GETOUT case) breaks the tie (38 against 36). The registers are then
  the original's and the count goes to 94 (75 with registers masked).

**Learned**
- What's left after the tie doesn't depend on it. fXBlend's frame slot is [esp+48h] here and [esp+3Ch] in the original
  (12 frame references, and floats aren't in the class-0 counts that decide the tie). fSidePos's inlined DotProduct is
  summed (x + z) + y here and (z + y) + x in the original. The copies after GetPositionToOpenCarDoor
  (`vecRoadHeight = vecOffset`) are stored in another order. So a natural statement for the tie alone can't match it.
- What doesn't move it: `fXBlend = fXBlend;`, an unused copy of fXBlend and Android's `= 0.0f` initialiser (still 12
  references); the DotProduct without Vector.h's brackets, or with the call bracketed (same x87 order); the DotProduct's
  arguments swapped (158, worse); OPEN_OUTSIDE's `>= 10.0f` (145).
- 457410 `CPickup::Update`: libGTASA's DWARF has `uint32 ModelIndex` (1100, with a location) that the draft lacks, but
  PC's original loads m_nModelIndex again at every model test (`movsx`, `cmp word ptr [edx+22h], bx`), which a local
  wouldn't give. Declared and not used it changes nothing (523 against 521). Noted on the draft.
- Android's `+ CTimer::GetTimeStep() * -0.008f` for the gravity step isn't PC's form: the original's constant (863984) is
  +0.008.

**Next**
- 6513a0 needs four things at once: one more class-0 range in the GETOUT case (or one fewer in a block pAnim spans
  unreferenced), one more real reference to fXBlend, the DotProduct order and the copy order. The last three are the
  ones to look for first, as they're new.
