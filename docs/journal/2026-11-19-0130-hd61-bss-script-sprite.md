# 2026-11-19: hd61, script.cpp's and Sprite.cpp's `.bss` defined and placed (#2746)

**Done:**
- **script.cpp** (a43c78-a95148): `CTheScripts`' 80 statics that only script.h declared, and `ScriptParams`, are
  defined in Android's order, which under the precompiled header comes out as the original has them:
  `ScriptParams`, `SwitchJumpTable` ... `ScriptSpace`, `pIdleScripts`, `pActiveScripts`, `ScriptsArray`, then
  `NumberOfScriptSearchLights` (last of the plain ones, as script.h's `GetNumberOfSearchLights` reads it first), the
  header constants and the ones with constructors. `CTheScripts::UpsideDownCars` (a4892c) wasn't another file's: it's
  a plain global of script.cpp's own, between `ScriptResourceManager` and `LocalVariablesForCurrentMission`, in
  Android's place. `Camera.h` is included first for `MIN_HORIZONTAL_ACCEL`'s place among the header constants.
- **Sprite.cpp** (c4b8d0-c6a168): `TempVertexBuffer`, `TempBufferRenderIndexList`, `TempBufferIndicesStored` and
  `TempBufferVerticesStored` (Android's Sprite.cpp has them; only Sprite.h declared them) defined with CSprite's
  statics and `verts`/`nSpriteBufferIndex` in the order that gives the original's. `VertexBuffer`'s 2D half is 1536
  vertices (c5f958-c6a158; `TEMPBUFFER2DVERTSIZE`, our name), not Android's 2048: IDA's `radiosityVertexBuffer`
  (c5f958, sprite2d.cpp's) is `TempVertexBuffer.m_2d`, and CSprite2d's buffer is full at 1532.
- `data-rows.py bss` placed both sections, 0x6fd68 bytes of `asm/bss`.

**Learned:**
- cl 13 8-aligns any `.bss` object of 64 bytes or more, of whatever type (an `int[16]`, a struct of 64 bytes, an
  array of classes); 60 bytes and less keep their natural alignment. `#pragma pack` and `__declspec(align(4))` on the
  type don't change it; `__declspec(align(4))` on the variable does. That's the 4-byte holes in script.cpp's range
  (a4895c, before `LocalVariablesForCurrentMission`; a44214 before `CardStack`), and why `g_ikChainMan` and
  `ms_colModelCutObj` 8-align in ours. The original has those two 4-aligned (IKChain.cpp's section starts at c1542c,
  right after BoneNode.cpp's 0x4c0c bytes, so its section is only 4-aligned): a typedef, `#pragma pack`, a static or a
  constructor and destructor don't do it, only `__declspec(align(4))` on the definition, which nothing backs.

**Next:** see the pull requests after this one.
