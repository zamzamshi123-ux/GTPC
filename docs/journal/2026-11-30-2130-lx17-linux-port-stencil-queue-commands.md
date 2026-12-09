# 2026-11-30: Linux port: the stencil test as the render queue's own commands (lx17, #4633)

Started on #4639's branch (lx15's stencil shadows) while it was open; main merged in once it landed.

**Done:**

- `rq/RenderQueue.h` and `rq/RQCommands.inl` have four new commands after `rqDepthFunc` (`PC:`; Android's game
  draws no stencil, so its queue has none): `rqEnableStencil` (on or off), `rqStencilFunc` (the comparison as an
  `RQDepthFunc`, the reference, the mask), `rqStencilOp` (stencil fail, depth fail, pass, as `RQStencilOp`s) and
  `rqStencilWriteMask`. `RenderQueue`'s three command arrays were 50 long, Android's count, and the four new
  commands outgrew them (the first build crashed in RenderWare's start, writing past them): they are `RQC_MAX` long
  now (`PC:`).
- `rq/RQEnums.h` has `RQStencilOp`, D3D9's `D3DSTENCILOP` order from 0; its handlers are in `rq/es2/RQES2State.cpp`
  next to `rqDepthFunc`'s, with `GLStencilOpFromRQ` (INCR/DECR wrap: `GL_INCR_WRAP`/`GL_DECR_WRAP`; the SAT ones
  clamp: `GL_INCR`/`GL_DECR`) and the depth test's `GLDepthFuncFromRQ` for the comparison.
- `barstate.cpp` queues them itself, as it does the depth test's: RenderWare's `RwStencilFunction` and
  `RwStencilOperation` are those enums' orders from 1.
- `renderer/glue/rwmbr_stencil.cpp`/`.h` are gone, and with them the reuse of `rqDebugMarker`'s slot.

**Verified** on Xvfb (Mesa llvmpipe), windowed 800x600, `GTASA_PORT_PLAY=1`, in a `bwrap` sandbox with its own `/dev`
and no `/run/udev`, effects quality very high by an uncommitted debug switch, frames 2900-3100 behind Grove Street:
the parked BMX's stencil shadow lies beside it on the ground as with main's glue (a run of main with #4636's branch,
the same frames), and nothing else darkens, so the stencil test restricts the darkening rectangle as before. The two
runs aren't pixel for pixel alike (the BMX's colour and CJ's idle pose differ between runs), so this is by eye, not
measured. No crash in the run. The `-DGTASA_PORT_RENDERER=null` build doesn't compile RWMBR. Nothing in `src/`;
matching gates: see the PR.
