# 2026-11-19: hd67, Game/Renderer's and Game/FrontEnd's calls without the FindPlayer helpers' defaults (#3358)

**Done:** the 123 calls of Game/Renderer (66) and Game/FrontEnd (57) passing a default explicitly drop it, as
`tools/check-defaults.py --check calls` lists them: all are the FindPlayer helpers' `-1` and FindPlayerVehicle's
`false` (with player.h's defaults, the same hunk as #3367's). No other value changes. Kept: specialfx.cpp's
`CMatrix m_mat(RwFrameGetMatrix(pFrame), false)`, as Android's `CMatrix(RwMatrix *, bool)` has no default.
