# 2026-11-14: solo6, the flag scan and CSkidmarks::Render (#310)

## Done

- **Flag scan.** Every game draft's diff (solo5's ranking re-run on main, 115 rows) counted for byte registers zeroed,
  set to 1 or tested, `setcc` into a register, a 1 in a callee-saved register, and byte flags on the stack, ours
  against the original's. Outside what solo5 covered, the drafts it picked (Resolutions 745920, RenderPickUpText
  455000, AddAcquaintanceEvent 606ba0, ChooseCivilianOccupation 612f90, CustomPipeRenderCB 5d9900, the follow-footsteps
  ControlSubTask 695090) aren't the flag tested after a join: an `and ecx, 1; test cl, cl` all forms fold, a dead store,
  an inlining verdict, an if-conversion, a flag kept in its argument slot and an inlined CVector operator. Nothing tried
  on those.
- **CSkidmarks::Render (720640): 316 bytes to 5, still a draft.** The alpha goes through an Int16 (symptom
  2026-11-14-0041), and with the members read through pSkidmark (the inner loop's included) the registers are the
  original's. A sweep of the read sites (256 groupings of aSkidmarks[C] against pSkidmark) puts the walking pointer on
  RemoveTime, as the original's, only with exactly one of the two FadeOutTime reads through aSkidmarks[C]. Left: the
  second vertex's x store is scheduled before the vertex pointer's step here and after it in the original; no statement
  order, pointer form or alpha placement moves it.
- Read only, from the 20-300 band: pluginEnvMatCopyConstructorCB, ComputeAvoidSphere, AddTrace, PreprocessHierarchy,
  FindWeaponLockOnTarget, ProcessOneOccluder, MainWndProc, DrawTriPlants, DrawRadar. Each one's comment already covers
  what its diff shows, and I found no natural form to try.

## Learned

- A `sar` kept ahead of a `movsx reg, reg16` before a shift-and-or packing is a 16-bit variable in the source, not a
  cast-free expression.
- The masked count and the byte count disagree in a draft where only a walking pointer's offset is wrong (every
  displacement shifts). The site sweep was scored by bytes, which found the offset; the masked count alone wouldn't have.

## Next

- 720640's last 5 bytes: the inner loop's induction steps (vertex pointer, then aPoints) and the store between them.
