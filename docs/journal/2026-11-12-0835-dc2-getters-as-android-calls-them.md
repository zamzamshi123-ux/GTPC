# Copies brought out by calling the getters as Android does (dc2)

**Done:** matched functions that read a member directly where Android's source calls an inline getter already declared in
our headers, so no declaration count changes. 3 copies match:

- conversations.cpp: `CPed::PedIsReadyForConversation` (43aba0, dual) tests `GetMoveState()` against `PEDMOVE_JOG`, `_RUN`
  and `_SPRINT` and calls `GetPedIntelligence()->GetEventOfType(19)`, as Android does. Its cl 13 and VC10 bytes are
  unchanged (`dual.py` still says dual, `make-patch.py` writes the same patch), and `CPed::GetMoveState` (`43a6c0`) and
  `CPedIntelligence::GetEventOfType` (`43a6d0`, the `add ecx, 68h; jmp` into `CEventGroup`'s) come out, conversations.cpp
  their first emitter.
- Renderer.cpp: `CRenderer::SetupVehiclePedLights` (553e40) as Android's two nested `CMaths::MultNorm`s, which gives the same
  bytes as the products it had and brings out `MultNorm` (`5530f0`) ahead of clouds.cpp's and lights.cpp's.

**Learned:** the bytes of a function don't change when a member read becomes the inline getter that returns it, so a copy
whose emitter's Android source calls a getter is often one line from matching; the getter has to be declared already, or the
declaration count moves (symptoms 0805, 0815).

**Next:** Renderer.cpp's `553110`/`553150` (byte getters at `+34h`/`+35h`) and `5531a0`/`5531b0` (the addresses of
`CVisibilityPlugins::m_alphaEntityList` and `m_alphaUnderwaterEntityList`) still need their Android names.
