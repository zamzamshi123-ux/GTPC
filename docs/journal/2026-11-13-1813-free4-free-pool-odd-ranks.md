# 2026-11-13: free4, CBike::ProcessControl's count and the free pool's odd ranks from 29

**Done**
- `CTaskSimplePlayerOnFoot::ProcessPlayerWeapon` (6859a0) matches: `GetAnimGroup()` in its two reload
  `BlendAnimation` calls, Android's `GetRwObject()` in the stealth path's `GetFirstAssociation`, and `CPad::WeaponJustDown`
  returning `bool` as Android's does (re-accepted under `?WeaponJustDown@CPad@@QAE_NPAVCPlayerPed@@@Z`). 125 -> 0
  normalised instructions. Not dual (VC10 differs), so a plain accept.
- `CBike::ProcessControl` (6b9250): notes only. The count of 6-10 extra symbols is function-wide (dummies at the top,
  middle, before fDotProd or at the end all give 22 bytes); sweeping 0-48 dummies gives 6-10 (8 best), 23-46 (but 37)
  next best. Measured by how far each change moves that window: a float getter for a member +1, Android's initialised
  `vecOrigMoveSpeed` -1, GetLine x7, CMaths::Max, Android's bSkipPhysics place and Android's factor orders 0. ddiff's
  ProcessControlInputs/DamageKnockOffRider helper lines don't apply (neither is inlined here). The third
  m_fBarSteerAngle product can't share the first two's rank, so the original reads it through another temporary.
- `CRoadBlocks::GenerateRoadBlocks` (4629e0): notes only. Every block but one chain (the else arm's store and the
  script road block) is the original's and in its order; three source shapes give the same bytes.
- `_rxD3D9VertexShaderDefaultLightingCallBack` (761170): rpworld.lib's d3d9vertexshader.obj has the original's
  instructions exactly, so the gap is the SDK compiler's, and it stays a draft.

**Learned**
- A getter for a plain argument next to a call argument moves the load ahead of the call into a callee-saved register,
  which can turn a whole function's registers round (symptom 2026-11-13-1813).
- helpers/s24/sd.py counts relocation noise: with our unrelocated `0`/`4`/`8` and the original's absolute addresses
  folded together, 6b9250 is 13 instructions off, not 39 (build/f4/sdr.py in the free4 worktree).
- A cheap check for RenderWare drafts: compare the SDK object's function with the original's instructions
  (build/f4/sdkcmp.py). 761170 is identical; 811410 (32), 7c90d0 (75), 81e720 (108) and 75f0b0 aren't the SDK's.

**Next**
- 6b9250: the count's cause is still open; candidates left are PC-only statements written with an extra named local or
  temporary somewhere in the function.
- Odd ranks 35-47 of the free pool (40c6b0, 4cd820, 81e720, 811410, 7c90d0, 710310, 75f0b0) weren't worked.
