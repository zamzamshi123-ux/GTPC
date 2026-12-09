# A local Android declares but never sets can have a DWARF location, and a `++`'s column names the loop's counter

Family: locals

**Symptom:** a draft whose registers and slots differ from the original's over a whole stretch (a loop counter in a
scratch register where the original has it in ebx, another local spilled instead of coloured), that pads of unused
valued locals bring close but never exact. `CCarCtrl::PickNextNodeToChaseCar` (426ef0) was 118 masked instructions off
this way, about 78 at best with two to five unused ints.

**Try:** read the function's locals with `tools/locals.py` in `../gtasa-android` and look for locals Android's text
DECLARES but never assigns: one that still has a location in libGTASA was set and used by the original. 426ef0's
`TargetX`/`TargetY` sit in D10/D9 from the function's start until `TargetOrientation` takes D9, so the original had
`TargetX = CarX; TargetY = CarY;` near the top and passed them to the GetATanOfXY call (where Android writes CarX/CarY).
Then read the loops' increment rows with `tools/lines.py --cols`: the file is indented with TABS (one column each), so a
postfix `x++` at column c on a line with t tabs means a counter name of c - t - 1 characters. 426ef0's adjacency loops
have their increments at 5868:20 and 5880:20, which is `ClosestNeighbour++` after three tabs (`NeighLoop++` would be 13;
the `for`'s `NeighLoop++` at 5903:56 confirms the tab count), so the original counted those loops in ClosestNeighbour
itself and had no `ClosestNeighbour = NeighLoop;`. Those two changes (plus Android's `ClosestNeighbour = 0;`) matched it,
with no pad: they were the "symbol count" the PickNextNode drafts were thought to need.
