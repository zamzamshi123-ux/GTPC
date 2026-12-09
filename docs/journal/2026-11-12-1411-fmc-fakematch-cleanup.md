# FAKEMATCH cleanup, fmA list from the bottom (fmc)

Worked `cleanup` FAKEMATCH issues on game code from the bottom of the list up, a cheap check (Android's form on current
main) for each, then a few minutes of variants on the close ones.

- Closed: #534 (FindOrientationForTrafficLightType: Android's one expression in brackets round the whole product), #721
  (LoadAdhesiveLimits no longer needs the empty CSurfaceData subclass; 21 alias files follow the global's decorated name),
  #751 (TaskSeekEntity's class constants where Android defines them; symptom 2026-11-12-1411).
- Partly: #616 (PedIsAcceptableInCurrentZone as Android), #729 (PointGunAtPosition and PitchForSlope through
  `GetMatrix()`, brief #1817's lever), #786 (GetComponentWorldPosition as Android in boat and bike), #836 (vx/vy go with
  #1988's bracketed DotProduct; infoPos goes as `m_pInteriorInfo->pos - GetPosition()`), #871 (rear rotor step local),
  #877 (CBoat's drag through GAME_AIR_RESISTANCE_MASS, as the other vehicle files).
- #410 and #687's shininess were done the same way by fma in #1990, so they're dropped here.
- Leads left in issue comments: #973 (Red, Green, Blue declaration order matches GetLightingFromCol now, but moves
  ApplySoftCollision by 2 bytes); #917 (a create flag gets the branches, 18 bytes off in the x87 schedule above).
- The float-local-for-a-clamp family (#616 UpdatePercentages, #695, #871 GenerateHeli) still resists every MAX/Min form.
