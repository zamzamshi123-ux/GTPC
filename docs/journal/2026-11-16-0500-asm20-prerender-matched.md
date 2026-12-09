# 2026-11-16: asm20, CAutomobile::PreRender matched

**Done:** took `CAutomobile::PreRender` (6aab50) from asm19's 163 masked instructions (12 with the frame masked) to an
exact match, accepted in the matching build.

- **The tow truck (163 -> 9).** libGTASA's DWARF and columns back what asm19 had read off the bytes alone: fRotAngle's
  location list moves from `s16` to the first ASin's `vsub` result, at column 15 of line 7855, so that line is
  `fRotAngle += CMaths::ASin(fTempDist / TOWTRUCK_WIRE_LENGTH);` after a negation (PC's `fmul -1`, `fRotAngle *= -1.0f`
  on the one row-less line ahead), with fTempDist the dot product; line 7859 assigns the second ASin to fRotAngle.
  That one change fixed every frame slot, both x87 orders and the instruction count (symptom 2026-11-16-0500).
- **The forklift (9 -> 4).** `else if (GetModelIndex() == 530 && m_aCarNodes[CAR_MISC_A])`, backed by line 7880's
  columns and the body's depth; it fixed the scratch turn at 6ac726 and a loop alignment later on (symptom 0501).
- **The combine** needed nothing: line 7908's columns put fAveWheelZ at 32 after `-CMaths::ATan2(`, and 7911's add is
  `fAngX + PI`, so asm19's unbacked form is libGTASA's.
- **The siren zeroes (4 -> 0).** The colours are declared at the top (the DWARF's line 7179) and zeroed in the siren
  block with Blue2's zero first: `Red1 = Green1 = Blue1 = Red2 = Green2 = Blue2 = 0;`, FAKEMATCH #2782 (symptom 0502).
- For the accept: CEMENT_TILT_ANGLE and CEMENT_ROT_SPEED_MULT are `static const` (the original reads them in .rdata,
  871050/54), PACKER_COL_ANGLEMULT and FORKLIFT_MOVE_MULT are used by name (libGTASA's columns, PC's reads of 87100c and
  871014), and the wheel loop compares with a literal 1.0f (the original reads the shared 1.0f, not
  BILLS_EXTENSION_LIMIT's copy, as MakeTyresMuddySectorList does). The statics' alias rows take their new scope numbers.

**Learned:** a DWARF location list that moves a float local to an operation's result register, at a compound
operator's column, says which local the original updated, and that can be the whole of a frame that's off everywhere.

**Next:** the other drafts asm19 freed (527fa0, 6d85f0, 710d50, 4e7990, 70e1c0, 70e2d0).
