# 2026-11-14: solo43, line-diff.py over the drafts that didn't compile, and the moved leads

**Done**
- solo40's scan (`tools/line-diff.py --drafts --fakematch`) left 69 functions that didn't compile in Android's file. A
  driver in my scratch folder (not committed) gets 55 of them compiling, through line-diff's `analyse` with `--prelude`
  and `--text`:
  - an undeclared name gets its declaration from our own source file (file scope, extern "C" blocks too), an enumerator
    of our headers as its value, a member function of ours declared as a free function, Android's header for a class, a
    stub (CReplay), or clang's suggestion;
  - a member Android's class lacks is renamed to an Android member of the same type (a load for a load);
  - a char * meeting a GxtChar *, an int meeting an enum, a missing bCheckWidget get a cast or a placeholder argument;
  - the function's multi-line statements are folded first, so clang's columns are the folded text's.
  The 14 left: five PC signatures that differ (CRadar::DrawBlips/DrawEntityBlip, CFont::ProcessCurrentString/ParseToken,
  CPad::GetWeapon), three private or protected members, the two CSkidmarks::RegisterOne overloads (line-diff picks
  Android's other overload), PedAttractor's std::vector and CustomCarEnvMapPipeline's D3D9 (both mobile rewrites), and two
  one-offs.
- Read the moved, split and stmt hunks, the 26 moved ones solo40 hadn't, but not GenerateOneRandomCar's. Leads acted on:
  - 68dc60 KillCriminal::CreateFirstSubTask: the partner test is the original's text now (DWARF names pDriverTask and
    eventHate, test negated, event first). Same bytes in cl 13 and VC10.
  - 6513a0 LineUpPedWithCar::ProcessPed: the CRAWLOUT case moved last, fXBlend first. cl 13 unchanged at 104, VC10
    against Steam 344 -> 290. The LOCKED case's move is 3 worse in cl 13, so it stays.
  - 5e2530 CPed::ProcessEntityCollision (matching): the slope branch's `/= mag2d` (Android's) matches. The head-stuck
    branch's reciprocal local isn't in the original (its columns are Android's two divisions), but the divisions swap
    vecNormal's x and y loads in the slope branch's Sqrt. Tagged FAKEMATCH #2437.
  - 4a2c40 FxEmitterBP_c::Render and 4a1940 RenderHeatHaze (matching): the size statements are in libGTASA's form,
    `size.x = size.x + (...) * sizeBias.x` and `size.x = size.x * (m_multSize / 255.0f)`. Still matching. The test stays
    `< 255`: Android's `!= 255` is a `je` where the binary has `jae`.
  - 46b460 ProcessCommands1900To1999's 1969: Android's two tests with the TimeTillNextBeat stores in both arms (the
    first test's columns are the original's). Same bytes; the second test keeps the TimeSinceLastBeat arm first.
- Read and left: 4e50e0's moved row is #891's return; 5f3dd0 and 6faec0 are mostly mobile code (0.911 and 0.773);
  the splits in carctrl, Population, pedpath, TaskCar and cover are clang's scheduling of statements written as ours are;
  script6's 1172 has mobile-only code in between; Trailer's suspension draft is cl-shaped throughout and needs more than
  a line-table hint.

**Learned**
- A column gap can be solved for an operand's length, and the DWARF's local names confirm it (symptom 2026-11-14-1002).
- The mobile line table's order of a case or an arm isn't always the PC layout's: where cl cross-jumps a tail, the bytes
  decide (symptom 2026-11-14-1002).
- With `/= mag2d` and `*= 1.0f / mag2d` both matching in one branch, cl's reciprocal fold (decompiling.md, the "several
  divides" row) holds there too, so a reciprocal local is never needed for the bytes alone, only for slots.

**Next**
- A default prelude for line-diff.py (the generic part: CReplay, the CPad names, RwRGBA's constructor), and the
  harvesting as an option, in a small tools pull request for the maintainer.
- The 55 newly compiled functions have about 1,800 hunk lines; I read the strong kinds only. Their `col` hunks with a
  different count of columns are the next ones to read.
