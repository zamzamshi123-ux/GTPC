# Static initialisers: the bare-`ret` atexit ones (sinit)

The 51 functions left in "Game/Static initializers" were four kinds: 13 atexit-only initialisers with a bare-`ret` atexit
function (26 functions), header-constant blocks in files with no clear owner (20), Collision.cpp's four static-matrix
destructors and the C runtime's `856c90`.

The bare-`ret` pairs had no stable key, as nothing in them refers to data. An `/Ob0` compile still left the `ret`; `/Od`
calls the destructor on the global and numbers `_$E<n>` exactly as `/O2` does (checked over every file with initialiser
rows), so the tools now take the key from an `/Od` compile for the names that have none. With that, defining each global as
Android does matched all 13 pairs; `gamma` needed an empty destructor, which the bytes demand.

Owners came from link order (alphabetical within a folder) checked against both `.text$yc` and `.text$yd` and the `.bss`
or `.data` slot right after a file's header constants. Two side findings: UserTracks.cpp sits between
AETwinLoopSoundManager.cpp and AEVehicleAudioEntity.cpp, where Android's AEUserRadioTrackManager.cpp would sort; and the
six header constants recorded under AEStreamTransformer.cpp (`84c430`-`84c4d0`) are in AECutsceneTrackManager.cpp's or
AEDataStream.cpp's place (their `.rdata` ends right before `CAEDataStream`'s vtable, and AEStreamTransformer.cpp links
much later, at `4f1750`). They match either way, so they were left where they are.

TaskCollisionResponse.cpp already emitted its six header constants (`852380`-`852420`); only the rows were missing.
