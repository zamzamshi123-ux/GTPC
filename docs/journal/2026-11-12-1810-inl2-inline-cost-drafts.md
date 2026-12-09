# 2026-11-12: inl2, call/inline mismatches in game drafts by cost

Task: after #2053's inline-cost measurements, scan every game draft for sites the original calls and we inline (or the
reverse) and find the natural argument or expression form that gives the original's cost.

**Done**
- Fresh `build.py --nonmatching` and `helpers/callcmp.py` over all 337 drafts (45 with call differences). Most are tail
  merges, switch layout or units with open PRs (Vehicle, Physical, Camera, Automobile, script, WaterLevel, Collision) or
  drafts claimed in the last six hours. Left for this pass: 453690, 5d9900 and 62a380.
- `CTaskSimpleUseGun::ProcessPed` (62a380): Android's `CWeaponInfo::GetAnimLoopEnd` for fLoopEnd makes cl call its copy
  (608f20) as the original does, 192 to 92 normalised instructions off (the rest is the known block layout). The getter
  sits in WeaponInfo.h under `#ifdef NONMATCHING`: declared for the matching build it flips the count-fragile 55a780 and
  5f8180. Alias row `?GetAnimLoopEnd@CWeaponInfo@@QAEM_N@Z,sub_608f20` added.
- `CPedPath::CalcPedRoute` (453690): early cost 83 doesn't move; weights only pass inlT with all three earlier loops as
  `while`, which also pushes AdvanceCurrentScanCode out of line. 144-combination sweep in the draft's comment.
- `CCustomCarEnvMapPipeline::CustomPipeRenderCB` (5d9900): the order of the original's functions says its helpers are in
  another source file (symptom 2026-11-12-1810).

Scripts (repointed rinl helpers, `lv2.py` scoring several callees per variant, variant files) are in the worktree's
`build/inl2/`.
