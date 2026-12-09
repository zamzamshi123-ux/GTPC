# The grass renderer's GenPointInTriangle

## Done

- `CGrassRenderer::GenPointInTriangle` (5dab00, labelled `calculatePlanLocation`, filed under #225) matches, in
  `PC_GrassRenderer.cpp` before `setMatColourAndTextureCB`. Android's header has it inline. PC calls it from
  `DrawTriPlants` (a draft), so `PC_GrassRenderer.h` declares it out of line, and it's Android's body.
- `setMatColourAndTextureCB` (5dac10) is already in the file. It's a static that only the `DrawTriPlants` draft
  uses, so it comes in when that draft matches.
- Two more that PC's headers declare and matched code calls, but nothing defined: `CCarAI::CarHasReasonToStop`
  (41c050) and `CTheScripts::GetUniqueScriptThingIndex` (4810c0), filed under Ped.cpp (#23). They're the first
  functions of carai.cpp's and script4.cpp's runs, so they're written there. PC's `GetUniqueScriptThingIndex` has
  only Android's ped group case.

## Learned

- An alias row that maps a source symbol to an asm label nothing has a row for is a function the source calls but
  doesn't define. There are about 25 more like these. Most are inline in PC's headers already, so they're copies the
  calling files emit.
