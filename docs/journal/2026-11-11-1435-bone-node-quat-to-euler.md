# 2026-11-11: BoneNode_c::QuatToEuler from Android's form, and notes on four drafts

**Done:** `BoneNode_c::QuatToEuler` (617080, #246) matches. The draft had been written from scratch to get its frame
right; Android's body, taken as it is, gave the original's matrix half and frame at once, and what was left was the
radian conversions of the x and z angles, which PC does in single precision (`fmul dword` by 180.0f and 1 / PI) where
Android's `atan2(...) * 180.0f / PI` is double. Float locals `xr` and `zr`, as Android already has `yr` for the y angle,
matched.

`BoneNode_c::EulerToQuat` (6171f0) is Android's form now too (quat written, then divided by the magnitude): 4 bytes off,
where it was 56, with only `mov eax, [esp + 18h]` placed after an x87 instruction it precedes in the original, the
kind of difference docs/symptoms/2026-11-11-1230-* found nothing for. It stays a draft, outside `#ifdef` as before;
`Limit` still matches.

Notes added to drafts tried again without a match: `CTaskComplexFollowPointRoute::GetNextWaypoint` (669420, a ternary for
the other modes gets their one copy; now the same size), `CTaskComplexDie::CreateNextSubTask` (6301e0).

**Learned:** when a draft was reworked away from Android's body to fix one thing, try Android's body as it is again
after the draft's other fixes: here it closed the half the rework couldn't.
