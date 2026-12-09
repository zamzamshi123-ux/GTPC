# 2026-11-27: #3750 (f21) the empty sub_452F90 as pedpath.cpp's first definition

**Asked:** census link7's 21 own functions out of place and land what an allowed change places (#3736's switch).

**Answer:** pathfind.cpp goes from 1 to 0, so `link7.py --compare` gives **20 of 11736** (13 objects) on its own, with
the same bytes, and LINK's `.text` bytes in place go from 89.83% to 90.26%. The empty function at 452f90 (`ret`, 16
bytes with its fill) moves from the end of pathfind.cpp's config to the start of pedpath.cpp's, and its definition
moves with it: `EmptyPedPathFunction`, as pedpath.cpp's first definition. h0 (#4211) and l7r (#3736) left it as a
config question for the maintainer, so this pull request is that question, ready to take or close.

## Why pedpath.cpp

- **Where it is.** 452f90 is directly after pathfind.cpp's last function (LoadPathFindData(int), 452f40+0x50) and
  directly before pedpath.cpp's first (RemoveNodeFromList, 452fa0). Every function in COFF is its own 16-aligned
  COMDAT, so the address can't tell the two objects apart.
- **Nothing names it.** No pointer to it in the file and no `call`/`jmp` to it. Android and libGTASA have no
  counterpart in either file (libGTASA's pedpath.cpp starts with CalcPedRoute at :31, its pathfind.cpp has nothing
  empty at its end), so its name stays invented, with the placeholder kept, as before.
- **Where cl emits it.** In pathfind.cpp, an empty function comes out in pass 1 at its definition. The original has it
  after LoadPathFindData(int), the last of pathfind's deepest chain of holds (SwitchRoadsOffInAreaForOneRegion →
  LoadPathFindData(stream) → SwitchRoadsOffInArea → SwitchPedRoadsOffInArea → LoadPathFindData(int)). h0 found only
  a dead `ThePaths.LoadPathFindData(0)` or SwitchPedRoadsOffInArea call puts it there: dead code nothing backs. As
  pedpath.cpp's first definition it's emitted first, in pass 1, with nothing to hold it, which is where the original
  has it.
- **LINK agrees.** With the function in pedpath.obj, pathfind.obj's code ends where the original's does, and the
  `.text` bytes LINK places at the original's addresses go up by 0x4942 (89.83% → 90.26%).

It isn't proof: it's the reading that needs no hold. The other reading (pathfind.cpp's, held by dead code) is the
class K question #4216 asks.

## Changed

- config/functions.csv: 452f90's file is Game/Control/pedpath.cpp.
- config/matched: the row goes from pathfind.csv to pedpath.csv as `?EmptyPedPathFunction@@YAXXZ`.
- config/labels: `_sub_452F90` goes from pathfind.csv to pedpath.csv.
- src: the definition leaves pathfind.cpp (where it was `EmptyPathFindFunction`) and is pedpath.cpp's first, with its
  comment (#2902's history kept).

**Measured:** build.py `matches` (23343eaae1b8ec10); `link7.py --compare` 21 → 20 own functions out of place, 14 →
13 objects. Gates: see the pull request.
