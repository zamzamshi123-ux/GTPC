# 2026-12-04: (num1) Core's, Control's and the peds' tuning literals explained (#4452)

Part of the leftover pass on #4452, as the vehicles', audio's and effects' PR did: one comment per tuning-heavy file,
before its first function, saying its bare float literals are tuning and arithmetic with no name known, and how many of
their values Android's file of the same name also has as literals.

## Done

Core's Camera, Init_overlay, player, Physical, Entity, Ropes, Stats, World, TimeCycle and Renderer; Control's carctrl
and pickups; Peds' Ped, PlayerPed, Population and PedIntelligence. Comments only; Camera.cpp, Init_overlay.cpp and the
other count-fragile units keep their symbol counts (a comment is no symbol).

## Learned

- Android's files have 91-100% of these files' float values (Camera.cpp 769 of 789, Init_overlay.cpp 238 of 251,
  TimeCycle.cpp 49 of 53), and name none of them.

## Next

- Tasks, Weapons and the renderer's files, in their own PR.
