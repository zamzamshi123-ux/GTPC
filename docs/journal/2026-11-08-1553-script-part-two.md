# 2026-11-08: script.cpp part 2

**Done:** #57's part left free after #931: 28 functions match (`CTaskSimpleNone`/`CTaskSimpleFinishBrain`'s inline
copies, `CMissionCleanup`'s constructor, `Init`, `FindFree`, `AddEntityToList` and `DoFadeScrewUpCheck`, most of
`CUpsideDownCarCheck` and `CStuckCarCheck`, `DrawScriptSpritesAndRectangles`, `RemoveScriptTextureDictionary`,
`CTheScripts::Init` and `Process`, `GivePedScriptedTask` and the object pool's `GetAt` copy). Ten are drafts: seven are
functions the protection moved and rewrote (the `66 83 F8` compare, short padding, swapped SIB bytes, `[esp]` with no
displacement), `CStuckCarCheck::Process` keeps a CVector's members in registers across a test, and
`ProcessCommands0To99` doesn't tail-merge its `op=` cases.

**Learned:** PC's `CTheScripts::Process` returns at once in replay playback, has no mission-retry states and keeps the
timers in locals 32 and 33; `CTheScripts::Init` reads 200000 bytes of `main.scm` with no version check.
`GivePedScriptedTask`'s `push ebp ... pop ebp` around one pool read is cl's own output, not a rewrite. The symptoms of
this date have the source forms that closed `DrawScriptSpritesAndRectangles`, `CTheScripts::Init` and the cleanup drafts.

**Decided:** `_textures` and `_currentTaskSequence` failed the name check and were renamed to
`CTheScripts::ScriptSprites` and `CTaskSequences::ms_iActiveSequence`, as main has since done too. `CDecisionMakerTypes` is declared in the file, as script4.cpp does, since no header has it yet.

**Next:** `CMissionCleanup::Process` and `ProcessCommands100To199`/`200To299` weren't started; the decision-maker inline
copies (4650a0 to 4652a0, 4684f0) need `CDecisionMakerTypes` in a header.
