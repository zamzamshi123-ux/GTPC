# A header-constant initialiser between two files' sets is the file in between

Folded into docs/decompiling.md#static-initialisers on 2026-11-14.

Family: data

**Symptom:** still-asm initialisers in "Game/Static initializers" that work out Camera.h's `MIN_HORIZONTAL_ACCEL`
(0.005 x 0.0625) or handlingMgr.h's five units, sitting after one file's complete set and before the next's. 84f9a0-84fa40
are all six, after NetMessages.cpp's set (84f900-84f980) and before BreakObject.cpp's (from 84fa60); 84e110 is
`MIN_HORIZONTAL_ACCEL` alone, after Main.cpp's six and gColourTop/gColourBottom and before Pad.cpp's set.

**Try:** each file includes a header once, so a second set is another file's: the one whose code lies between the two in
`.text`, and whose `.bss` the stores land in. 84f9a0's targets (bb421c-bb4230) come right after
`CNetworkPC::sm_network_up` (bb4218) and before BreakObject.cpp's `g_BreakablePlugin`: NetworkPC.cpp's, whose code is
between NetMessages.cpp's and BreakObject.cpp's. 84e110's (b72cac) is after Main.cpp's statics and before
`CPad::TempKeyState`: ModelIndices.cpp's (53ed30, between Main.cpp and Pad.cpp). A file's own `.bss` globals come first
and its header constants after (AEWeatherAudioEntity.cpp: `sfWindFreq` at b6baf8, then `MIN_HORIZONTAL_ACCEL` at
b6bb00). Neither file includes those headers in Android's source, so the initialisers stay in asm until an include
turns up. Where no file's code lies between (850dd0-850e70, between Ped.cpp's and PedAttractor.cpp's sets), it's a file
with no code.
