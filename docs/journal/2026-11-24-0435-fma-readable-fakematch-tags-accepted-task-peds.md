# 2026-11-24: FAKEMATCH tags accepted as readable, Game/Task and Game/Peds (fma)

**Done.** The maintainer's 2026-11-24 ruling (step 1, see the RenderWare entry of the same morning) for `src/Game/Task`
and `src/Game/Peds`, comments only.

Accepted (30 sites): TaskAttack.cpp's brackets (#2055), static square (#4010), hoisted currentCombo and doubled reset
(#3008) and written-out GetRandomTrueFalse (#3473); TaskBasic.cpp's operator- (#3473); TaskCar.cpp's else (#983);
TaskCollisionResponse.cpp's missing locals (#3818) and written-out cases (#3675); TaskGoTo.cpp's reference local
(#2264); the IsWeaponFlagSet tests (#2625); TaskPlayer.cpp's members for getters (#2193, #3818) and overwritten store
(#3759); Ped.cpp's and PedGroup.cpp's forms (#3818), PedGeometryAnalyser.cpp's locals (#2151, #2387), PedGroup.cpp's
written-out loop and PedIK.cpp's locals (#3489), pEntity's scope (#1067) and the written-out Magnitude (#4006).

Kept (unreadable): TaskAttack.cpp's goto (#2686); Ped.cpp's always-true tests (#2303); PedFight.cpp's pad (#2518);
PedIntelligence.cpp's dead pEntity store (#1067) and nested do-while(0)s (#2672); PlayerPed.cpp's always-true tests
(#2356, #1208).
