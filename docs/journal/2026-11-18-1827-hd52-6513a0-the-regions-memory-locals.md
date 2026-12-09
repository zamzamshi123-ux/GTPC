# 2026-11-18: hd52, 6513a0: the memory locals of the 4's region (notes only)

**Done:** `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0, #256) is still a draft, 1 instruction off. I mapped the
memory locals of the region the exception state's 4 spans (GETOUT, matCar's constructor to matPed's destructor) in
the exe, in our frame log and in libGTASA's DWARF. Then I measured about 30 source variants on Android's plain getters
with hd35's block hook, stock and with pAnim forced to 31.

**Learned:**
- The region's locals are the same in all three, with the same types. In our IL only vecOffset's three pieces are
  colouring ranges. The quaternions, the cache and the matrices have their address taken by calls. rwQuatSlerp and
  the conversion macro's RwV3ds are only read by x87 loads, and a struct becomes ranges only when it's read whole by
  an integer copy (symptom 2026-11-18-1827). So the slerp macro's six blocks can't gain a range without code, and
  none of the copy, pointer-local or written-out macro forms moved the 4 off 13.
- A block boundary in the GETOUT tail, before the state stores, does take the 4 below 9 (-2 with a `bIsUpsideDown`
  test around the tail, -1 with an `fFrac` test, 3 with a `try`). With hd38's codeless pAnim lever as well it's
  70/20, and what's left is the test's own code and the duplicated arm. None of the empty forms tried survives to
  colouring as a block.

**Decided:** notes only, in the draft's notes block. Nothing matched, so there's nothing to tag.

**Next:** a form that splits the GETOUT tail (or matCar's block) at colouring and leaves no code: something the jump
optimiser removes after register allocation, as it does with the merged m_pMat tests (hd51).
