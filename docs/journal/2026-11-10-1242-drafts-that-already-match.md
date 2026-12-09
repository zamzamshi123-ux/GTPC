# Four drafts that already matched

## Done

- Compared `try-func.py --all`'s verdicts with the `nonmatching` rows: six drafts said `matches`.
- Accepted four of them, which each needed only their wrapper taken away:
  - `CVehicle::ProcessWeapons` (6e3950, #22);
  - `CRadar::ShowRadarTrace` (583f40) and `ShowRadarTraceWithHeight` (584070, #184), with `CRadar::LimitToMap`'s body
    taken out of `#ifdef NONMATCHING`;
  - `CBulletTraces::AddTrace` (`sub_726af0`, #311), with the other `AddTrace`'s body (723750) taken out of it.
- `LimitToMap` and the other `AddTrace` are still drafts, compiled but not linked.

## Learned

- `--all` compiles a draft with the file's other drafts. One that only matches that way needs a draft callee's body in the
  file ([symptom](../decompiling.md#the-build-the-tools-and-the-toolchain-tools)).

## Left

- `CCam::Process_DW_CamManCam` (51b120) also matches under `--all`. Its comment blames symbol numbers, and Camera.cpp is
  being worked on (#26), so it was left.
- `D3D9GetTransScaleVector` (5d84c0) is in #225's chunk, and cl only emits it for its caller, a draft.
