# 2026-11-15: ProcessCurrentString 45 -> 3 with every store after the branch it follows (colour2)

**Done:** looked for #2616's repeated-store lever in the drafts whose gap was put down to colouring (71a220, 6e1a60,
4c8e60, 4c4570) and in a scan of every game draft's hunks for register-only differences and constant loads only the
original has. Priorities were read with the per-block hooks (helpers/colour/hk2.py) on a logging compile of each
variant, scored with tools/rank-drafts.py.

- 71a220 `CFont::ProcessCurrentString`: 45 -> 3 masked instructions. FirstWord takes bl, as in the original. The colour
  lever was the newline arm's resets (LineCharStart, NumberSpaces, LastWordEndx, FirstWord) written after the fCurrentX
  if/else, where the original's join has them: Details.Centre's range drops from -38 to -58 (docs/symptoms/
  2026-11-15-1143-*). The rest came from the other stores the original makes after their branches: TempCoorx = x in
  the else arm of `if (!Details.RightJustify)` (both arms that set it), fCurrentX's 0 in an else arm at the top, and
  FirstWord, PreviousColourTokenUsed and LastWordEndx set before the fCurrentX test. What's left is the original's
  second `cmp byte ptr [esi], 0; je` on the way into the loop. An `if` round the loop gives two tests but one load into
  al (5 masked).
- 4c8e60: `pFrame = (RwFrame *)assoc.pObject` for the test and for SetVehicleComponentFlags leaves the zero's refs at
  35, so the compare still isn't admitted (#2535). No change.
- 6e1a60: the gap is inside the inlined DoHeadLightEffect(1, ...), which matches on its own, so its text can't move.
  4c4570's two found blocks don't share their tail because the else block's temporary takes edx (scratch, #2612) and
  the tables' first tests are folded. Both are unchanged.
- The scan found no other draft whose diff is mostly swapped callee-saved registers and has an extra known-value
  constant load. 695090's `mov ebx, 1` is #2451's dropped constant 1 (needs +9).

**Learned:** the lever is broader than a repeated store. A store the original makes in a join or an else block, which
the source makes before the branch, changes which blocks a range lives through. cl moves no store across a branch, so
the original's block for each store is evidence of where its source had it.

**Next:** the double entry test in 71a220. The guard copy of the loop test gets folded into an earlier identical test's
load. Something in the original keeps the two loads apart.
