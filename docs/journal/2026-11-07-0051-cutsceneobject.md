# CCutsceneObject and the cutscene camera's splines

#211. Eleven of the chunk's twelve functions match: `CCutsceneObject`'s eight from `src/Game/Objects/CutsceneObject.cpp`, and
three of the four that turned out to be `cutscenecamera.cpp`'s, which went in `src/Game/Core/cutscenecamera.cpp`.

`FindSplinePathPositionFloat` is a draft, 12 bytes away after about 15 tries. See its comment.

`dwClumpAnimExtOffset` and the `a7`, `a8` and `a9` labels became Android's `ClumpOffset` and `CTimeCycle`'s shadow tables across
`asm/`, for the name check. `CMatrix` has its real size now, 0x48, with the `m_pRwMat` and `m_owner` that Android gives it.
`CCutsceneObject::SetupLighting` and `RemoveLighting` are Renderer.cpp's, so they stay declared here, in #167's chunk.

The named `CMatrix` locals are #635. Next: `Process_FlyBy` and the two small functions after it, in `cutscenecamera.cpp`.
