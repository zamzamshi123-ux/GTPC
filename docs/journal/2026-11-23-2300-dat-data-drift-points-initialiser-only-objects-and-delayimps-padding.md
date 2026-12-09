# 2026-11-23: dat, the data's drift points under LINK 7.0: initialiser-only objects ranked by their data, and DELAYIMP's d3d9.dll padding (#3736)

**Job:** every point where `.rdata` and `.data` stop being at the original's address under `link7.py --emulate-order`,
by cause, and the causes fixed. This entry is the link7.py part; the source parts are in their own pull requests and
entries (PedFight.cpp's `.data`, the header constants in AECutsceneTrackManager.cpp, RenderWare's skind3d9.c and ML
objects, GUID_NULL).

**How:** a scratch script (dat's `where.py`, kept in ~/.cache/gtasa-maintainer/dat/) finds, for each of the reference
link's `.rdata` and `.data` input sections, where LINK's image has its bytes (pointers aside, as `section_drift`
compares them), and prints every input where the shift from the original's address changes. Comparing symbols alone
misses the unnamed sections: the header constants' blocks (`_MAX_HORIZ_MOUSE_ACCEL`), asm/'s data and RenderWare's
strings have no name both maps share.

**Done:**
- `object_order` ranked an object by its first code contribution, and for an object whose only code is `.text$yc`
  initialisers (scriptdebug.cpp, stunts.cpp, MapStats.cpp, network.cpp, PedAI.cpp, PedRoutes.cpp, TaskCounter.cpp,
  pager.cpp, lightning.cpp) that's at 84xxxx, past every object's code, so the nine came after LIBCMT's members and
  their data after the game's. Code from FUNCLETS on (funclets and initialisers, their own group after `.text`)
  doesn't rank an object now, and one with no code is ranked after every object whose contributions come ahead of its
  own in any section group (it was the first group met: network.cpp came between NetMessages.cpp and NetworkPC.cpp by
  its initialiser, where its GUID puts it after NetworkPC.cpp's strings). Each was a drift point of 4 to 0x1c bytes in
  `.rdata` (scriptdebug.cpp at 85a418, stunts.cpp 85a58c, MapStats.cpp 863b38, network.cpp 866e40, PedAI.cpp,
  PedRoutes.cpp, TaskCounter.cpp, pager.cpp, lightning.cpp each 4 or 0xc).
- asm/'s 884c39 (7 bytes, `aC_1`) isn't given to LINK: it's the padding after DELAYIMP's `d3d9.dll` at 884c30 (its
  first byte 0x96, as at 8a1fa4), which LINK writes itself with the name. Given, it put 7 bytes ahead of RenderWare's
  `.rdata` (asm/'s data-only objects are on the command line, RenderWare's members come after all of them) and the
  name's padding was there twice.

`link7.py --emulate-order --compare`, section_drift (origin/main d2eb199e5 / after):
- .rdata: 15.35%, from 85a32c / 30.06%, from 85a32c (asm/'s script9.cpp COLMISSION pair, docs/data-left.md);
- .data: 73.12%, from 8d21f8 / the same (PedFight.cpp's, the next pull request);
- .text: 9.02% / 9.05% (the initialisers come in the original's order), first drift still 460630.

**Left in .rdata after all five pull requests**, by cause:
- *asm/'s data inside a game object's run* (docs/data-left.md's blockers): script9.cpp's COLMISSIONTUBE/TORUS copies
  at 85a32c (torus first under the precompiled header), Camera.cpp's 0x144 at 862f98 (the movie tool's table, no
  header known) and TaskAttack.cpp's 0.0225 at 86d9c0 (no backed form). LINK puts each after its object's run, so
  every input from 85a32c on is shifted, and the alignment-phase shifts after them (Dummy.cpp's vtable at 8638c0,
  TaskBasic.cpp's at 86db18 and its double at 86e4a0: 4 either way at an 8-aligned item) go with them.
- *library data in asm/*: 0088df44's 0x6c zeros at the end of the `.rdata` group (no library's section has them):
  asm/'s data-only objects are on the command line, so LINK puts it ahead of RenderWare's `.rdata` (874c18, +0x68).
- From 88e24c on, the EH tables (`.xdata$x`) follow the function order (#3750).
- `.data` is 100% in place with all five.

**Gates:** all passed (build.py `matches`, original 23343eaae1b8ec10, patched equal, try-func --all 0 failed, --nonmatching --link-only built, check-relocation 0 unexplained, link7.py --nonmatching --check exit 0, gen-ide.py --check, check-build-tools.py 0 problems).
