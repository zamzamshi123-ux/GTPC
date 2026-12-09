# cp2: inline copies placed in the run of the first file that emits them

## Done

84 still-asm copies match, each the only slot with its bytes in the run of the first file that emits its name
(2026-11-11-2121). They came from cp1's sweep (2026-11-11-2037) re-run on main, with its references worked out for every
address, including those cp1 left out for a still-asm function of another unit in between: those were all one-line
copies of 16 or 32 bytes. Each was tried from its file, then `--accept`ed: no alias rows were written, only labels.

By file: 40 from EventHandler.cpp (4b7e50-4b8b50), 10 from Events.cpp, 4 each from ColStore.cpp and PedIntelligence.cpp,
3 each from script10.cpp, script11.cpp and train.cpp, 2 each from Route.cpp and script8.cpp, one each from streaming.cpp,
gamelogic.cpp, script.cpp, script13.cpp, script4.cpp, script9.cpp, AnimManager.cpp, Frontend.cpp, Ped.cpp,
PedTaskRecord.cpp, TaskCollisionResponse.cpp, cargen.cpp and occlusion.cpp.

## Left

- 12 that the same rule ties in Camera.cpp's runs (`420b00`, `420bc0`, `420bd0`, `5096c0`, `509720`, `509730`, `5098a0`,
  `509900`-`509930`, `5099c0`), as Camera.cpp's earliest matched real function (`420c40`) makes its place in `.text`
  uncertain, and 9 of TaskJumpFall.cpp's (`677df0`-`677f10`), held by SalihOPP (#261).
- 37 whose name also has its bytes in an earlier file's run, 12 past a bigger function of another unit, and those in held
  issues or the Audio units.
- Order within a run, vtables and asm callers settled nothing: see the symptom.
