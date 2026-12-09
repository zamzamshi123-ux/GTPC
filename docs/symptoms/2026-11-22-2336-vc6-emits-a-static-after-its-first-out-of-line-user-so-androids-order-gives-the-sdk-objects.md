# VC6 emits a static function after its first out-of-line user, so Android's definition order gives the SDK object's order

Family: tools

**Symptom:** under `tools/link7.py`, rwcore's `bapipe.obj` and `baerr.obj` come a few members later than the
original's (after `batkreg` and `baresour`, and after `babincam`). LINK walks the names still unresolved in the order
they were first asked for, and in rpworld's `baclump.obj` that order is its symbol table's: the RW 3.6 SDK's object
asks for `_rxPipelineGlobalsOffset` (AtomicDefaultRenderCallBack, its 4th function), `RwResourcesFreeResEntry`,
`_rwPluginRegistryInitObject`, `RwErrorSet`, `_rwPluginRegistryGetSize`, `RwCameraStreamGetSize`, which pulls bapipe,
baresour, batkreg, baerr, batkbin and babincam, the original's order. src/RenderWare/world/baclump.c defined its
functions in an order of its own (RpAtomicCreate first), which ld never minded.

**Try:** define the file's functions in Android's order (RWMBR/SDK/world/baclump.cpp, which libGTASA's DWARF lines
confirm: every static first, then the rest). VC6 doesn't emit a static where it's defined: it holds it back until a
function that needs it out of line is compiled and emits it after that one (AtomicSync after RpAtomicCreate,
DestroyClumpLight and DestroyClumpCamera after RpClumpClone, the stream callbacks after RpClumpStreamWrite). So in
Android's order the object's functions come out exactly as the SDK's baclump.obj and the original (749120-74bf40) have
them, and its undefined names in the SDK object's order. The statics' definition order doesn't show in the object, but
it does move the front end's symbol numbers: with DestroyClumpLight and DestroyClumpCamera where Android has them,
RpClumpClone's two reloads swap (DestroyClumpCamera's symbol in bucket 43 of 64, above the TKLists' 14 and 19; the
window rwext and vc6sched found in 2026-11-15). Find a place for a static VC6 holds back by sweeping its position with
`il-dump.py SOURCE --grep NAME`, which takes seconds, and confirm the candidates with try-func: here 3 functions
before Android's place gives bucket 11 and matches. Tag the placement FAKEMATCH: in the original's build the window
depended on how many symbols the SDK's headers declared, which nothing on disk records.
