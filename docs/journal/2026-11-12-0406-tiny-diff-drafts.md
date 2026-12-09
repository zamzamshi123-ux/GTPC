# 1-5-byte drafts (ntiny)

A pass over drafts left 1 to 5 bytes off after several searches, trying to find out why cl made the one choice that differs.

- `RwTextureCreate` (7f37c0) already matched in the form #1898 left: its row is accepted.
- `DecodeAlpha3BitLinear` (81f0c0, VC6) matches with the row step in the last loop's `for` statement
  (`j++, pImPos += width - 4`): as a statement after the inner loop VC6 reloads the stride into ebx, not edx (#1861's
  "pointer steps in the for statement's increment").
- `CCam::Process_Cam_TwoPlayer_Separate_Cars_TopDown` (513be0) matches with the minimum height as a literal instead of
  Android's `const float MINHEIGHT` local (the valued-locals count). Compiled in the matching build, its function static
  moved `Process_DW_CamManCam`'s stack slots (109 bytes), so it sits at the end of Camera.cpp.

The logging compiler only reports the inliner, so for register and scheduling ties the reasoning came from small test
files compiled with it. Two findings (symptoms 2026-11-12-0406 and -0407): a lea's base and index follow cl's operand
order (a call's result goes first ahead of a local, the later-defined of two locals goes first), which explains
ProcessAnimGroups and CalcGoToTaskType; and a call block cl shares between two branches gets `mov ecx` ahead of its last
push, which is 639530's and AddWheelDirtAndWater's difference. Neither turned into a source form that matches.
`CalculateWavesForCoordinate` reads 0.577 from the file's own .rdata: a `static const float` gets its x term right and
turns the other two. Each draft's comment lists what was tried.
