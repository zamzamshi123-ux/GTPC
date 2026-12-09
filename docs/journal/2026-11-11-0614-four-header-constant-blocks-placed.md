# 2026-11-11: four more header-constant blocks placed, and Events.cpp's two queue destructors

**Done:** 26 of #383 and #384's functions match. Route.cpp (849620-8496c0), bridge.cpp (8496e0-849780),
conversations.cpp (8499e0-849a80) and fxUtils.cpp (84b730-84b7d0) now include Camera.h and handlingMgr.h, which gives
each its six startup constants; nothing that already matched moved. Events.cpp's `atexit` functions for
`CInformFriendsEventQueue::ms_informFriendsEvents` (8561f0) and `CInformGroupEventQueue::ms_informGroupEvents` (856210)
already compiled to the original's bytes, and nobody had recorded them.

**Learned:** a file's header constants are the first thing in its `.rdata`, so the data after a block names its file
([symptoms](../symptoms/2026-11-11-0614-header-constants-start-their-files-rdata.md)). The same evidence leaves seven
blocks with two or more candidates each, listed there.

**Decided:** the blocks with two candidates stay in asm, as nothing in this binary picks one. Route.cpp gets the block
that's either Route's or autopilot's, as functions.csv files autopilot's code under Route.cpp.

**Next:** the rest of #383 is mostly blocks in files with no unit, the `atexit`-only initialisers with a bare `ret`
(still no stable key), claimed units (carai, Camera, TaskJumpFall, TaskCollisionResponse, the audio files) and the
function statics' destructors that come with their functions.
