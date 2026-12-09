# 2026-11-06: PipelinePlugin

**Done:** all of `Game/RwStuff/PipelinePlugin.cpp` (#320): `PipelinePluginAttach`, `GetPipelineID` and `SetPipelineID`, and the
four plugin callbacks that `config/functions.csv` had put in `NodeNamePlugin.cpp` (#319): `pl253F2F3_construct`,
`pl253F2F3_copy`, `plugin_253F2F3_read` and `pl253F2F3_getSize`. They use the plugin ID `0x253F2F3` and its offset, and
`PipelinePluginAttach` registers them in the places Android's `PipelineConstructor`, `PipelineCopy`, `PipelineStreamRead` and
`PipelineStreamGetSize` go, so they took those names. All seven matched from Android's source, with the PC's own get-size
callback (always 4) and no write callback.

**Learned:** the tools can't place a `static` function, and a `static` global breaks the link in a file that includes
RenderWare's headers, because of the strings cl writes after the string table for `rwplcore.h`'s `#pragma comment`s. Accepting a
caller after its callees had been accepted and linked wrote aliases from each callee to itself, which broke the linker script.

**Decided:** `gPluginOffset` and the callbacks aren't `static` here, as a FAKEMATCH (#404), rather than leaving the chunk in asm
for a tools fix. `functions.csv` still lists the callbacks under `NodeNamePlugin.cpp`, as it's outside what `verify` takes; the
matched rows are in `PipelinePlugin.cpp`'s lists.

**Next:** fix `coff.Object.externalise()` and `functions()` and put `static` back (#404). Android's `NodeNamePlugin.cpp` has a
`gPluginOffset` of its own, which can't be external under the same name while this one is.
