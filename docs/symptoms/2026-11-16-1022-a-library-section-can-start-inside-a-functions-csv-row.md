# A library's sections can start inside one of functions.csv's rows

Family: tools

**Symptom:** a library object's code section matches the exe at the start of a row of `functions.csv`, but the row is
bigger than the section, and what follows it in the row isn't padding: `sub_818db0` (192 bytes) is qtmlClient.lib's
`_NewHandle` (26 bytes, padded to 32) followed by five more of `ClientToolboxAPI.obj`'s 26-byte glue functions that
nothing in the game calls by a name IDA saw. Of QuickTime's 705 placed sections, 464 start inside a row. A scan that
only tries rows' starts misses them, and one that skips sections under 8 bytes misses `_callQTMLInitInternals` and
`_callQTMLTermInternals` (8194b0 and 8194c0, a 5-byte `jmp` each). Two sections with the same masked bytes
(`__CallComponent` and `__CallComponentFunctionWithStorage`) both match the first place they fit, which leaves the
second's address (819500) looking unmatched.

**Try:** search each member's code sections in the member's order, from where the last one ended to no more than one
alignment further on: Microsoft's linker keeps a member's `/Gy` sections in their order and drops the unused ones, so
each section that's linked is right after the one before it or not there. That placed all 705 of qtmlClient.lib's
sections in 8180d0-81e400 with nothing left over, the three above included, and the relocations' targets agree with it
(`__CallComponentAddr` is 8e2a10 and `__CallComponentFunctionWithStorageAddr` 8e2a14, as the asm of 8194e0 and 819500
reads them). config/libraries/ has a row per section, not per function of `functions.csv`.
