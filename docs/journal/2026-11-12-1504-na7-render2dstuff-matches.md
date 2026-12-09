# 2026-11-12: Render2dStuff matches (na7)

**Done:** `Render2dStuff` (53e230, Main.cpp, #161) matches. na1 had it at 27 bytes off, all in the three
`screen / 2 + distance * scale` sums, whose `fiadd` cl put after the first argument's push. A scratch file with the four
`DrawRect` calls reproduced that, and showed that neither the target (`/G3` to `/G7`, `/GB`) nor the order of the call's
parameters moves it: what does is brackets round the product, which the scale macros hud.cpp and darkel.cpp already have
(`HUD_Y(a) ((a) * (RsGlobal.screenHeight / 448.0f))`). Main.cpp now defines the same two macros, and the six scaled
sizes go through them. No FAKEMATCH: the brackets are the macro's own.

**Learned:** brackets round a scaled size change where cl schedules the x87 op that consumes it, here by two or three
instructions (docs/symptoms/2026-11-12-1504). The integer half, the stores and the slots were already right.

**Next:** the other drafts of na7's list: FireInstantHitFromCar (73ec40), RenderHeatHaze (4a1940),
ResetAverageWeapon (541290), UpdateVariables (5618d0) and TestForBuildingsOnTopOfEachOther (563950).
