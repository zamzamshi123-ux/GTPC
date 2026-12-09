# 2026-11-14: solo59, the leads solo54's line-diff scan left

**Done**
- 554b10 `CRenderer::ScanBigBuildingList` (#1766): 2166 and 2167 have the int subtraction, conversion and multiply at
  one column (25) and the add at 57, a macro's single column (11-14-0248) followed by a written-out `+ 100.0f`. Neither
  Android's headers nor libGTASA name it (its `.debug_macinfo` is empty), so it's `LOD_SECTOR_TO_WORLD(n)
  (((n) - 15) * 200.0f)` in Renderer.cpp, named as ours. Its own brackets are the bracketed form, for x and y alike,
  and it matches; line-diff then gives both lines the original's two rows. Tag removed.
- 59a030 `Interior_c::Shop_PlaceFixedUnits` (#544): the original's first branch is lines 256-258 (the `else if` is on
  259), room for one statement, and the DWARF has no onLeft. Android's `Shop_PlaceCounter(CGeneral::GetRandomTrueFalse())`
  matches now that General.h's body is the if/else. Tag removed.
- 6144b0 `CPopulation::PickRiotRoadBlockCar` (#1082): no List local, and the test is the `&&` chain on the inlined
  GetVehicleList (its row's column is the first `&&`'s with `if(` and the cast-and-call ahead). The index test goes on
  the two row-less lines between MI's and the test's, as `if (C < 0) continue;`, which clang drops. It matches; the tag
  stays on the `continue`, as its text is a guess.
- 4abac0 `CEventSource::ComputeEventSourceType` (#1751): the DWARF's names (iSourceType, pEntityCreatedEvent,
  pPedCreatedEvent, const pointers) and its GetType inline in place of GetIsTypePed. Still only the else store gives
  the null path its own `xor eax, eax`: nested ifs, `else return`, a return inside the block, an uninitialised
  iSourceType with an else in both ifs, and the constant first are 0x63-0x69 bytes or fail. Tag stays.
- 61d0b0 `CTaskSimpleFight::FightHitCar` (#2055): the rows are `.00075f * pHitCar->pHandling->fMass * fStrikeDamage`
  (and `.01f`), the constant first; that order with the mass bracketed matches, the bare one doesn't. Tag stays.
- 6f4040 `CDoor::Process` (#2396): Android's `m_fAngle += m_fAngVel;` is 4 bytes longer, all in the compares (an `fstp`
  and three reloads). Moving the `m_nDoorState = 0` if ahead of the `+=` gives the original's x87 code, so it's the
  conditional block between that stops cl forwarding the member, whatever it stores. Tag stays.
- `--prelude`/`--text` by hand for the six line-diff couldn't compile: CPad::GetWeapon (Android's signature and Task.h;
  mobile's function is 228 instructions to our 62, similarity 0.19), CFont::ParseToken (GxtChar signature; 2059-2061 are
  `r = CMaths::Min(color.red * 1.5f, 255.0f);` and so on, no fRed locals: #2397's tag is right), CHud::DrawCrossHairs
  (0.35, a mobile rewrite; fOffsetx is in the sprite block in the DWARF), CRadar::DrawEntityBlip (Android's
  signature, `.dir`, the colour argument; `dir` is the DWARF's at 1323, unbracketed: #2331 stays), CHud::DrawRadar
  (0.48, touch code) and CHud::DrawHelpText (20 instructions on mobile). Preludes and texts are in the scratchpad's
  solo59/fix, `*.prelude2` and `*.cpp2`.

**Learned**
- 11-14-1326 (three files): a conditional byte store between a member's update and its reads makes cl reload it; a
  constant written first in a product is moved last by cl; row-less lines can hold a test clang proves false.

**Next**
- CDoor::Process: a form that puts the member's reads in the store's block, or the store out of a block of its own.
