# Row-less lines between two rows can hold a test clang proves false

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: control flow

**Symptom:** PC's `CPopulation::PickRiotRoadBlockCar` (6144b0, #1082) tests each loop's index (`test edx, edx; jl` to
the increment) before reading the vehicle list, where Android's text has nothing. libGTASA's rows put MI's declaration on
4943 and the list test on 4946 (and 4955 / 4958 in the second loop), with no row on the two lines between in either loop.
The test is one `if` at two tabs whose single row is at its first `&&` (column 84 is `if(` plus the 69-character
GetVehicleList call plus ` != 5 `), not Android's switch, whose row would be at the keyword. `if (C < 0) continue;` on
those two lines gives the same rows (clang drops it, as C is never negative) and cl keeps it: with the chain, it matches
without the `Int8 List` local.

**Try:** when PC's code has a test Android's text lacks, look for row-less lines at the place it would go: a test clang
can prove false leaves none. It isn't proof of the text (a comment leaves none either), so the form stays tagged.
