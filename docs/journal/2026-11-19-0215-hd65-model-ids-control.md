# 2026-11-19: hd65, Control's literal model IDs to ModelIds.h's names (#3350)

**Done:** the 16 files of src/Game/Control with literal model IDs use `MODEL_*` from Core/ModelIds.h, each including
it: cheat.cpp (57, its weapon models' requests), carctrl.cpp (53), carai.cpp (14), garages.cpp (9), gangwars.cpp (9,
`WaveWeaponMI`), roadblocks.cpp (9), script.cpp (8), script6.cpp (7), pickups.cpp (6), replay.cpp, script8.cpp
(2 each), darkel.cpp, script3.cpp, script7.cpp, script10.cpp (1 each), and script12.cpp (4). Same bytes.
- carai, carctrl, cheat, garages and replay waited for #3356, which had them open, and were done on top of it.
- The same rules as Vehicles' (journal 2026-11-19-0150): comparisons and assignments with a model index, streaming
  calls' arguments and a model switch's cases only. darkel's loop bounds (`MI < 800`, `MI < 400`) and roadblocks'
  comment quoting a form read off the asm are numbers, not models, and stay.
