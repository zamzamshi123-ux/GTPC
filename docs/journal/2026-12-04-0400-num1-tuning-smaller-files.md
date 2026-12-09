# 2026-12-04: (num1) the smaller files' tuning literals explained (#4452)

The last of the leftover pass's tuning PRs on #4452: one comment per file, before its first function, saying its bare
float literals are tuning and arithmetic with no name known, and how many of their values Android's file of the same
name also has as literals.

## Done

Audio's AEAmbienceTrackManager, AEFrontendAudioEntity, AEGlobalWeaponAudioEntity, AEPedAudioEntity and
AERadioTrackManager; Control's script2, script5, script8, script9, trafficlights and gamelogic; Core's Wanted;
Buildings' IplStore; Interiors' Interior; Peds' PedFight, PedGeometryAnalyser, PedGroup and PopCycle; Vehicles' Bmx and
handlingMgr. Files with 15 to 39 float literals each, 92-100% of their values in Android's. Comments only (PedGroup.cpp's
5f8180 keeps its count).

## Decided

- Left out, for a pass of their own: Collision.cpp (62% of its values in Android's), Fire.cpp (81%), fxLoad.cpp (no
  match: its values are the effects file's own), osw.cpp (its leftovers are explained in #4452's osw PR), Radar.cpp,
  font.cpp and streaming.cpp.
