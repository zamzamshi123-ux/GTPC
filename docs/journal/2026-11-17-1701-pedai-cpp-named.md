# The PC-only Peds unit is PedAI.cpp

**Done:** the placeholder `src/Game/Peds/PedA_PCOnly.cpp` (#3077) is renamed `PedAI.cpp`, with its config files and functions.csv rows. The name is the maintainer's, from an earlier GTA's debug info that has a PedAI.cpp in this place; SA's Android build and libGTASA have no such unit. It sorts between Ped.cpp and PedAttractor.cpp in both orders. The FAKEMATCH tag goes, closing #3075. Build unchanged (`matches`).
