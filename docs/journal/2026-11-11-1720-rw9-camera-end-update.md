# rw9: _rwD3D9CameraEndUpdate, and two d3d9device.c drafts closer (#341)

Second batch from the "other" groups of 2026-11-11-1712-rw9-renderware-drafts-sorted.

- `_rwD3D9CameraEndUpdate` (`7f98d0`) matched, with a StretchRect call per filter
  (2026-11-11-1720-a-branch-to-one-of-two-pushes-is-a-call-in-each-arm). `_rwD3D9CameraClear`'s StretchRect now has
  the same form (1448 bytes off against 1456); the rest of that draft is the 9044 compiler's frame.
- `RwD3D9SetLight` (`7fa660`): written with the growing first (`index >= MaxNumLights`), as the original has it. 168
  bytes off against 174, but cl still puts the cache compare's block after the return, where the original has it between
  the growing and the copy. A `while` for the clearing loop, an `else if`, `!= FALSE` and an if/return for the result
  made no difference.
- Tried, no change: `D3D9ConvA1R5G5B5ToR8G8B8A8` (`7ffc70`), whose original is `test ah, ah` / `jns`. A signed byte
  test, a `RwInt16` sign test, `& 0x80` on the high byte and a `?:` all came out branchless or longer. `RwEngineGetSubSystemInfo`
  and `RwEngineGetVideoModeInfo` return the failed request's 0 left in eax, which is the per-return family, so they're
  filed wrong in the sorted list.
