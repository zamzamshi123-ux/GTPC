# fmcf: FAKEMATCHes skipped as count-fragile (#1259, #1600, #1233)

Task: #1999 showed FindCriminalRatingString (55a210), ReadIniFile (5bccd0) and 4be7d0 match at every declaration count,
so retry the FAKEMATCHes earlier rounds skipped as "count-fragile".

- #1259: the issue's swapped `StatTypesInt` loads were in the inlined `FindCriminalRatingNumber`, written in a PC-only
  sum order. Android's sum order and enum names now match, at all 65 counts (nsweep), for 559080 and 55a210; Android's
  `else if (CriminalRating <= 0)` still differs (the MAX form stays). The pad stays for ConstructStatLine (55a780, same
  25-of-64 set as #1999).
- #1600: ReadIniFile has no workaround left; Android's `'\0' || '#'` test order differs, so PC's order is the original.
  Init_overlay's pad stays for LoadHandlingData (5bd830, 0-21, 23, 30-64 match). TaskPlayer.cpp's note named ReadIniFile.
- #1233: the original's 14th unwind state has no action, so it's a folded `new`; an empty-destructor local doesn't give
  it; the `&&` form of the dead block matches too. No locals or temporaries with destructors in the function, and
  Android's text gives 13 states. Left as it is.
- Opening a new cleanup issue for the two remaining pads (so #1259 and #1600 could close) was refused by the permission
  system, so both stay open with the pads tagged to them.
