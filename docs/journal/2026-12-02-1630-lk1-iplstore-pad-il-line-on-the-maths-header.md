# 2026-12-02: IplStore's Placeable.h copies in place, through a tagged IL-only Pad.h line on the maths header (#4475, #4829)

**Done:**
- IplStore.cpp reads `../Core/Pad.h` right after IplStore.h. It's tagged FAKEMATCH #4829 (cleanup + ai, sub-issue of
  #4475).
- The unit goes back from PLACEABLE_PCH_UNITS to MATHS_PCH_UNITS (a `.pch` list change under the standing approval,
  listed with its evidence in build.py).
- IplStore.obj's run now matches the original's: CVector2D(CVector) 404360, CSimpleTransform::GetTranslate 404380,
  CMatrix::GetTranslate 404390, CPlaceable::GetPosition 4043a0, CBaseModelInfo::GetLodDistanceUnscaled 4043b0.
- Copies out of order (seq2) go 7 -> 5 (IplStore 2 -> 0), with own 0. LINK 7's first `.text` difference is now 406c90
  (streaming) instead of 404380.

**How it was found.** A scratch script (`objord.py`) compiles one unit as build.py does and runs seq2's weighted LIS
over its own object. Each try costs about 2 s.
- Under the maths header with no extra line, CSimpleTransform::GetTranslate leads the run, because the unit parses
  Placeable.h at ~6,216. GetPosition comes last.
- Then I added one line right after IplStore.h:
  - each of Android's own include lines (all 21), moved there: none gives the run;
  - World.h, Frontend.h, FileLoader.h, Game.h, Debug.h, PedType.h, KeyGen.h, AudioEngine.h and Placeable.h: none
    does;
  - Pad.h does, 0 out.
- Pad.h also works nowhere else. Ahead of IplStore.h it puts the maths copies out. After CutsceneObject.h it's too
  late. Under the placeable header it leaves CSimpleTransform's copy out.

**Why it's tagged.** Android's IplStore.cpp doesn't include Pad.h, so the line is there only for its IL (14:21Z rule).
pchR and rw4 showed there's no `.pch`-only form, and that libGTASA's Placeable.h text is ours.

**Gates** (main 7f8949b15 + this):
- build.py `matches`; both exes start 23343eaae1b8ec10, and the normal exe equals config/gta_sa_normal.sha256.
- try-func --all: 0 failed.
- `count-windows --shifts -2:2 --check`: passes.
- gen-ide --check: 0 (ide/vs2002 regenerated).
- --nonmatching --link-only: built. check-relocation: 0 bytes with no pointer. link7 --nonmatching --check: exit 0.
- `.bss`/`.rdata`/`.data` groups are all in place.

**Left:** PLACEABLE_PCH_UNITS now holds only pickups.cpp.
