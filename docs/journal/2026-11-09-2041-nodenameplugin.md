# NodeNamePlugin

**Done:** all of Android's `Code/RwStuff/NodeNamePlugin.cpp` in `src/Game/RwStuff/NodeNamePlugin.cpp`: `NodeNamePluginAttach`
(`72fab0`), `SetFrameNodeName` (`sub_72FB00`), `GetFrameNodeName` (`72fb30`), and the six callbacks #318 lists as
`pl253F2FE_construct` to `pl253F2FE_getSize` (`72f9c0` to `72fa80`), which are this plugin's (ID `0x253F2FE`), as
`NodeNameConstructor`, `NodeNameDestructor`, `NodeNameCopy`, `NodeNameStreamWrite`, `NodeNameStreamRead` and
`NodeNameStreamGetSize`. Nine functions, all matching, the callbacks and `gPluginOffset` `static` as Android has them.

**Learned:**

- `GetFrameNodeName` matched once it returns from inside the `if`, where Android sets a local and returns it once; the
  local starts as `xor eax, eax` before the test, and the original tests first.
- `NodeNamePluginAttach`'s references to the callbacks fail the name check (`went to pl253F2FE_getSize`) until the
  callbacks are accepted and the build is run again, as in symptoms/2026-11-07-0009.

**Next:** nothing in this file. `functions.csv` still has the six callbacks under `MemoryMgr.cpp`.
