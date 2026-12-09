# #215: part of Init_overlay.cpp

17 of the 52 match: the smaller functions, with `ValidateVersion`, `CFont::Initialise`, `CHud::Initialise`, `CGame::Init3`,
`InitialiseEssentialsAfterRW` and `InitialiseCoreDataAfterRW`, `LightsCreate` (six extra directionals on PC), `CPedStats` and
`LoadEventIndices`, which is a member and not static here (`ret 8`).

Left, untried or with a first try only: `CGame::Init1`, `Init2`, `InitialiseRenderWare`, `CTempColModels::Initialise`, the big loaders,
`CCamera::Init`, `CTimeCycle::Initialise`, `CPopCycle::Initialise` and `InitModelIndices`, mostly for want of declarations, and the
`sub_`s (`CLinkList` and copy constructors that need their class found first).

`ifpFilesAllocated` and `animationStyleCount` are declared by their label here, as `aThisFileIsNotV` is in #147: the name check fails on
`ms_numAnimBlocks` and `ms_numAnimAssocDefinitions` from outside their own file.
