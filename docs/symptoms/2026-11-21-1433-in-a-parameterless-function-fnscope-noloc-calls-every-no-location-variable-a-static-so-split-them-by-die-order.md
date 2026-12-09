# In a parameterless function fnscope_noloc calls every no-location variable a static, so split them by DIE order

Family: locals

**Symptom:** a DWARF scan says a function's no-location variables are all function-local statics, and the function
takes no parameters at all. Or a scan says our text lacks a plain local that libGTASA's DWARF has, and it never
flagged it before. Android's `tools/dwcmp.py` `fnscope_noloc` walks a subprogram's children and stops at the first
`DW_TAG_formal_parameter`. With no parameter it never stops, so it reports every variable with no location and no
`const_value` as a static, unused plain locals included. nol's and dmp's earlier scans used it, and 84 of the
variables they called statics weren't (rmt #3701, nol3 #3703). `this` is a formal parameter, so a member function
that takes only `this` isn't affected.

**Try:** read the children in DIE order. In libGTASA's DWARF (LLVM 5), a subprogram's children come in this order
(nol4 #3706):

1. its statics (`DW_OP_addr`, `const_value` or no location);
2. its parameters;
3. its locals that have a location or a `const_value`;
4. its no-location locals, in declaration order;
5. its lexical blocks.

So in a parameterless function a no-location variable is a static only if a variable with a location, a `const_value`
or an address comes after it, or if a variable declared on an earlier line comes after it. A `DW_OP_addr` static opens
the leading group as well: CTheScripts::Process's `RestoredHealth` comes right after the static `TimeToWaitTill`, so
it's a static too. When every variable has no location and they're in declaration order, the DIEs can't tell statics
from locals. Read that way:

- **nol3 (#3703) added 32 plain locals in 21 functions**, all byte-neutral in 18 non-fragile files. Among them
  are CStreaming::DeleteAllRwObjects' `nLeft`..`nTop`, CPools::CheckBuildingAtomics' `pool`, `pEntity` and `i`
  (Pools.cpp:193-196, with Android's `GetBuildingPool()` initialiser), CPopCycle::Update's `pPlayer`, the Birds',
  CCTV's and CCheckpoints::Render's locals, and the scripts' Save/Load temporaries. All but one are unused. The used
  one is DoGameSpecificStuffAfterSucessLoad's `bool bSwitchOff = CGangWars::bGangWarsActive;`
  (GenericGameStorage.cpp:208): libGTASA's row 356:20 is the initialiser's column after `\tbool bSwitchOff = `.
- **nol4 (#3706) made two statics from DIE order:**
  - CGarages::PlayerArrestedOrDied's unused `GarageToBeTidied` (garages.cpp:2530): DIE 4959, no location, listed
    before `Index` (4958, `const_value` 0). Android has it as a plain local, and the DWARF overrules that.
  - CWaterLevel::HandleBeachToysStuff's `static bool bIsFirstBall;` (WaterLevel.cpp:3184): DIE 6022. Its DIE and
    `prevBeachBallCreatedPos`'s (6023) come before `PlayerPos`'s, which is declared earlier (6015).

  Both cost nothing: an unused static with no initialiser emits no symbol, and the objects and data were unchanged.
  lds8 (#3709) did the same for CWaterLevel::RenderWater's unused `TweakDist`, `Mode`, `Sh1` and `R` (DWARF 2142,
  2219, 2224, 2246; WaterLevel.cpp:2056, 2116, 2120, 2143 after that PR). Their DIEs come before `Arg`'s (2238),
  which has a location. `TweakDist`'s line is inside the sea-bed loop, but its DIE is the subprogram's own, which only
  a static can be. Android has all four as plain locals.
- **DIE order isn't the bytes.** CCarCtrl::GenerateOneRandomCar's `PlayerForGeneration` (767, before `DirX`) is a
  static by DIE order. But PC keeps it in a register and a stack slot for `FindPlayerCentreOfWorld(...)`, and a static
  would add `.bss` loads and stores, so the static is mobile's and ours stays plain. The jet pack's `offset` and the
  swim's `fxMults` were read as the same case, but they aren't (rvn, #3713). The function-level `DW_OP_addr` static
  is the one ours already declares static (TaskJumpFall.cpp:3483's nozzle `offset`, 4226; TaskPlayer.cpp:2272's
  bubbles `fxMults`, 2985), and the other copies, the ones PC builds on the stack (TaskJumpFall.cpp:3458, 3471;
  TaskPlayer.cpp:2187), are block locals in the DWARF too. Before you call a function-level static mobile's, look for a
  same-named variable in the function's lexical blocks (`fm/nol4/blockvars.json`).

For functions with parameters `fnscope_noloc` is right. nol4 checked all 479 `DW_OP_addr` statics in libGTASA, and
every one is a direct child of its subprogram, none in a lexical block: clang gives a block's static the function as
its scope. No variable before the parameters has a `const_value`, and lexical blocks always come after all of a
scope's variables. So the parameterless side was the only gap, and nol4's `stat.py` has now been through it. Kits:
`~/.cache/gtasa-pc/fm/nol3/kit/` (`scan.py`, `check.py`) and `fm/nol4/kit/` (`stat.py`, `statp.py`, `scan4.py`,
`rev2.py`). nol3's scan lost the declaration lines of variables that have an abstract origin, in 17 functions, and
nol4's resolves them; without that, HandleBeachToysStuff's inversion doesn't show.

**Order checks read `decl_line`, not DIE order (dwl, #3788).** Within one scope the groups above put located locals
ahead of no-location ones, so a check of our declaration order against the DIEs' order reports inversions that aren't
there. `CPatrolRoute::Reverse` (Route.h:161-176) declares `a` then `b` in its loop body, and libGTASA's block lists
`b` (Route.h:324, a stack location) before `a` (320, no location). dwl's compare.py sorts each scope's variables by
`DW_AT_decl_line` before comparing order, and only DIE order splits statics from locals, as above.
