# 2026-11-18: hd37, 6513a0: what a block's ranges are (notes only)

**Done:** `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0, #256) is still a draft, 1 instruction off. I added each
referred range's name to hd35's cl 13 block hook and matched the `tv0` ranges with the function's `constants` lines,
to work out what the three missing priorities (water 9 -> 13, gravity 12 -> 13, pAnim 30 -> 31) could come from. Then
I swept source forms with the other two priorities forced, so that a right fix alone would give 0.

**Learned:**
- A block's "ranges" are every integer-class range an IL operand in it names, whatever its reference weighs: the
  register candidates, the constant temporaries (the 0 of each null test, the exception state's 4, the anim-id
  constants) and memory locals such as vecOffset's pieces. A virtual call's this and vtable temporaries and the integer
  copies of floats aren't there: they come after colouring (symptom 2026-11-18-1027).
- So a codeless extra range can only be a constant used as an immediate, or a memory local named in an instruction the
  block already has. Each select arm is one address computation, so it has neither to add.
- Any range added where pAnim lives through costs pAnim a point, so the water and gravity fixes would take pAnim to 27
  unless the range is pAnim's. tv1778, the range pAnim ties with, is only in the GETOUT case's block.
- About 30 forms (gravity arm, water getter, the pAnim side, the matrices) gave 4 to 481 lines with the others forced.
  None gave 0. The draft's notes list them.

**Decided:** notes only, as nothing reached 0.

**Next:** a form that names a constant or a memory local in the water arms or the gravity blocks without code. Or
one that gives the GETOUT case's block one more range, which raises pAnim over tv1778.
