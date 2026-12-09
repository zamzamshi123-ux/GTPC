# A location list of constants across an `if` is an update of the constant, not a fresh store

Family: locals

**Symptom:** libGTASA's DWARF gives a local a location list of constants only, for instance `=3 =5 =7` for
CPopulation::ChooseCivilianOccupation's MaxUsage (612f90). Android's `MaxUsage = (...) ? 5 : 3;` and our `MaxUsage =
3; if (...) MaxUsage = 5;` both give a register for the 3-or-5 under r15c (`r3 sp+0x24`, `=3 r3 sp+0x24`). cl needs
the 3 stored first (`mov [esp], 3; je; cmp; jle; mov [esp], 5`), and the ternary and an if/else are 18 bytes off.

**Try:** raise the constant instead of replacing it: `MaxUsage = 3; if (...) MaxUsage += 2;`. Under r15c the
debug value of `MaxUsage + 2` folds to a constant, which gives `=3 =5 =7` exactly, and cl gives the same bytes as the
store-then-override form. The row's columns then fixed the test's text too. Row 2453 has 6, 39 and 42: the `&&` at 39
is 18 characters past `CGame::currArea`, which `!= AREA_MAIN_MAP` fills, and `NumberOfPedsInUseInterior` starts at 42.
Landed in #3489's part for that function.
