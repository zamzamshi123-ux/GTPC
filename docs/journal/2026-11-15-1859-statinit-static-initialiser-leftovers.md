# 2026-11-15: the last static initialisers, stubs rescanned (statinit)

**Done:** 84d330, Camera.h's MIN_HORIZONTAL_ACCEL, matches in AEWaterCannonAudioEntity.cpp (it now includes Camera.h).
The 0.005 at 862de4 and the store at b6badc fit it or AEWaveDecoder.cpp; libGTASA's per-unit header lists put it with
the audio entities, which all have blocks, and AEWaveDecoder.cpp with the decoders, which have none
(docs/symptoms/2026-11-15-1859-*). functions.csv files it under "Game/Static initializers"; it belongs under
Game/Audio/AEWaterCannonAudioEntity.cpp.

Rescanned every function with no row (2027 in Game and RenderWare) against a fresh full build's objects with
helpers/chunkopen/scan-any.py, in both modes. No copy came back: unit mode finds only symbols already accepted elsewhere,
and all mode only the known wrong-unit hits (`mov eax, ecx; ret` stubs against Automobile/Vehicle's `CMatrix::GetRight`,
404a10 against ColAccel's CColDefAccelItem constructor, 5327c0/5327d0 against bare `ret`s). Of the 128 functions in
nearmiss/open-chunk-asm.txt, 11 have rows now (4c5930, 6a0590, 6e52d0, 509870, 5329f0, 61c170, 61c1e0, 6672f0, 685720,
6d56a0, 421120).

**Left:** 84f9a0-84fa40 (after NetworkPC.cpp's vtables, strings and an unreferenced GUID in `.rdata`, so netload.cpp or
network.cpp, both code-less; the GUID {CB0355D0-E1FB-11D2-8165-006097D95162} is in none of deps/' headers), 84e110
(MapStats.cpp or ModelIndices.cpp, neither with data of its own) and 850dd0-850e70 (no file sorts between Ped.cpp and
PedAttractor.cpp: link order is case-sensitive, as Core's lowercase files after World.cpp show). 856c90 is the CRT's.

**Next:** the GUID at 866e40 would settle the Network block if a header defining it turns up (a GUID a file defines comes
ahead of its header constants, as osw.cpp's IID_IMediaControl does).
