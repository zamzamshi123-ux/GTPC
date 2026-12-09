# near3: three near drafts (71a220, 5d8590, 4c4570)

- **5d8590 sub_5d8590, 4 -> 2 bytes.** The operand ranks of the move test and the dot product are the fields' symbol
  numbers, and a field is numbered at its first read (docs/symptoms, "a field's number comes from its first read").
  vecMove built by its constructor and the move test written `y*y + x*x` give y $31 and x $256, which drops #2615's
  bracket round x*x and puts the dot product's x term second, as in the original. Left: inside the x term vecForward.x
  ($268) still outranks vecMove.x ($256); the original needs vecMove.x read for the first time after vecForward.x.
- **71a220 CFont::ProcessCurrentString, still 3.** An `if` round the loop shares one load with the loop's guard for
  every test spelling tried (a signed char cast, NewStringChars[0]) and with a store to the escaped
  PreviousColourTokenUsed between the two. With loop rotation patched off in a logging C2 the two loads stay separate,
  but the latch becomes a jmp to the header, so that's not the original's shape. libGTASA's loop line 1561 has rows
  [9 41~]: r15c puts a while's compare and branch on the keyword's column (2) for every loop form tried, so the
  original's line holds something at column 41 that Android's `while` hasn't. Lines 1558-1560 have no rows.
- **4c4570 SetupVehicleUpgradeFlags, still 43.** The second found block's edx is a round-robin turn downstream of the
  colouring (the original reloads pName in both loops, picks this draft doesn't make with pName in ebp), so it goes back
  to the unfolded first NULL tests. A table pointer local changes nothing.

Helpers: ~/.cache/gtasa-pc/helpers/near3/ (rv.py, cv.py: variant runner that also prints a function's commute lines;
ldl.sh: line-diff with one line of 71a220 replaced; v/*.py specs).
