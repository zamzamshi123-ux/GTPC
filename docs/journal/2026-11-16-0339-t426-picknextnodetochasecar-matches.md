# t426: PickNextNodeToChaseCar matches; PickNextNodeRandomly measured

Branch `game-picknextnode-zsrv`, issue #27. Targets: `CCarCtrl::PickNextNodeToChaseCar` (426ef0, 118 masked
instructions off) and `CCarCtrl::PickNextNodeRandomly` (42de80, 292).

## 426ef0: matched (FAKEMATCH #2758)

- The word -1 the original stores in the orientation arm (4271c7) isn't ClosestNeighbour's: it goes to ClosestCandidate's
  slot, the one the loop fills and the end copies to NewNode. `ClosestCandidate.SetEmpty()` gives it (a word store of
  Region); `= EmptyNodeAddress` copies a dword. ClosestNeighbour is Android's `= 0`, from the `xor ebx, ebx` it shares
  with the loop's zero stores. libGTASA has no row or inlined SetEmpty there, so it's tagged.
- That alone left the registers (ClosestNeighbour spilled where the original keeps it in ebx, 120 masked). With the
  adjacency loops counting in ClosestNeighbour (no NeighLoop copy) and 2 to 5 unused ints it matched, so I looked for
  backing instead of a pad: libGTASA's columns put both loops' increments at column 20 (`ClosestNeighbour++` with tab
  indentation), and its DWARF gives the unused-in-Android TargetX/TargetY locations from the start until TargetOrientation,
  i.e. `TargetX = CarX; TargetY = CarY;` used in the GetATanOfXY call. With those two no pad is needed.
- Measured on the way: SetEmpty after ClosestOrientation is 15 bytes off; Android's `Neighbours == 1` 1 byte off.

## 42de80: unchanged

Combinations of five Android-text forms, 1-40 unused valued ints (284 at best) and loop-form changes (`Neighbours >
Loop`, `++Loop`, `&& !bHappyWithNode` in the condition) don't give the first and third loops' ecx piece of Loop. The
third loop with `&& !bHappyWithNode` is 255/177 but 0x2a bytes too long. Lead in its comment: libGTASA's first loop has
its compare and steps on the `for` keyword's column (5114:2), unlike the other two loops.

Scratch: `.wt/t426/build/t426/` (vr.py variant runner scoring with rank-drafts, plain and --registers; v*.py, w*.py).
