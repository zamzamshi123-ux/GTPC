# TempColModels

Issue #19. `CTempColModels::Shutdown` matches with Android's code as it is. It's the only function of the file in the chunk:
`Initialise` is at `5ba8c0`, filed under `Game/Core/Init_overlay.cpp` as on Android, and the file's static initialisers and
their `atexit` destructors are at `849470` to `849600` (under `Game/win/osw.cpp` and `Game/Static initializers`) and `856030`
to `856100`.

The other 21 functions, `41b400` to `41b780`, are the inlines `Route.cpp` (#20) uses, emitted ahead of it: `CPools::GetPointRoutePool`,
`GetPatrolRoutePool` and `GetNodeRoutePool`, then `CPool::GetIsFree`, `GetReference`, `SetIsFree` and `SetReference` for each of
`CPointRoute`, `CPatrolRoute` and `CNodeRoute`, then `New` and `Delete` for each (element sizes 0x64, 0x1a4 and 0x24). They stay in
asm for that file.

The thirteen `CColModel` globals are declared but not defined: defining them brings their dynamic initialisers and destructor
thunks into the object, which the build can't place, and the link fails (docs/symptoms). Without the definitions the name check
refused two labels that weren't Android's, so `colModel` and `_cutsceneObjColModels` are renamed to `ms_colModelDoor1`'s and
`ms_colModelCutObj`'s Itanium names across `asm/`. `Shutdown`'s order of calls is Android's, which puts names to the
placeholders `unk_968e20` to `unk_968fa0` in the alias list (Ped2, Door1, Bumper1, Panel1, Bonnet1, Boot1, Wheel1, BodyPart1,
BodyPart2), and `CModelInfo::Initialise`'s use of them agrees with Android's for Door1 to BodyPart2.

Next: the static initialisers could come here once the build places `.text$yc` and `.text$yd`.
