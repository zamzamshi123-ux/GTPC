# 2026-12-04: a script's bike cop is a bike cop (GTA_FIXES, from SilentPatch, spC, #5007)

**Done.** SilentPatch's (MIT, by Silent; contributed there by Wesser) "biker cop spawned as a normal cop" fix,
rewritten as plain source under `GTA_FIXES` in `CRunningScript::GetCorrectPedModelIndexForEmergencyServiceType`
(script.cpp).

**Cause, in our source.** The script commands that make a ped (`CREATE_CHAR`, `CREATE_CHAR_INSIDE_CAR`,
`CREATE_CHAR_AS_PASSENGER`, `CREATE_CHAR_AT_ATTRACTOR`) take a ped type and a model. For `PEDTYPE_COP` they build a
`CCopPed`, whose constructor takes a cop type, not a model, so `GetCorrectPedModelIndexForEmergencyServiceType` turns
the model into one. Its switch has `MODEL_LAPDM1` in the city cops' case with `MODEL_LAPD1`, `MODEL_SFPD1` and
`MODEL_LVPD1`, so the bike cop becomes `COPTYPE_NORMAL`, and `CCopPed` gives that the area's foot cop model
(`CStreaming::GetDefaultCopModel`). `COPTYPE_MOTORCYCLE` is the type `CCopPed` makes with lapdm1.

The stock main.scm (1.0) never asks for it: its 19 lapdm1 creations (`CREATE_CHAR`, `CREATE_CHAR_INSIDE_CAR`) use the
mission ped types 24 and 25, and script.img has none. A script that asks for a cop with lapdm1, a mod's, gets the foot
cop.

**The change.** Under `#if defined(GTA_FIXES)`, lapdm1 has its own case, giving `COPTYPE_MOTORCYCLE` for a
`PEDTYPE_COP`; the other models are as before. Without `GTA_FIXES` the case list is PC's.

**Next.** The CREATE_BIRDS command and the mission script fixes on #5007's list.
