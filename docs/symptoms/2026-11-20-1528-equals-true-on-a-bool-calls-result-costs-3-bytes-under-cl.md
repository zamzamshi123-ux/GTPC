# `== true` on a bool call's result costs 3 bytes under cl

Family: flow

**Symptom:** libGTASA's columns on a condition line are a few characters longer than ours, and Android's text has
`== true` after a bool call that ours tests bare. Clang gives the same code for both.

**Try:** keep the bare test; cl 13 doesn't fold `== true` into it. `CAERadioTrackManager::ChooseDJBanterIndex`
(4ea2d0, AERadioTrackManager.cpp; lhd #3594): row 3155 fits Android's `if (CGameLogic::LaRiotsActiveHere() == true)`,
and that spelling is 3 bytes off at +c3 under a whole-file try-func, where ours,

```cpp
if (CGameLogic::LaRiotsActiveHere())
```

matches. It is listed as cl-needs-ours on #3403. The other columns that lhd flagged in that function were `if(`
spelling, not a difference of structure (nst #3602).
