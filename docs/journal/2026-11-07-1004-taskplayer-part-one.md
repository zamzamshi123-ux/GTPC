# 2026-11-07: TaskPlayer.cpp, the small and medium functions

**Done:** #264. 17 of the chunk's 37 functions match: CTaskSimplePlayerOnFoot's constructor, destructors, GetTaskType,
Clone, MakeAbortable and ProcessPed, and CTaskSimpleSwim's constructor, destructors, GetTaskType, Clone, MakeAbortable,
ProcessControlAI, CreateFxSystem, DestroyFxSystem and ApplyRollAndPitch (sub_68a8e0, called on GetTaskSwim()'s result in
CPed::PreRenderAfterTest as Android's is). PlayIdleAnimations, PlayerControlZeldaWeapon and CTaskSimpleSwim::ProcessPed are
drafts, each one difference from matching. The nine 16-byte placeholders at 68b590-68b610 are unreferenced inline copies
emitted before TaskPolice.cpp's functions, left in asm. ProcessPlayerWeapon (6.4 KB), PlayerControlFighter, Ducked and
Zelda, and Swim's ProcessControlInput, ProcessSwimAnims, ProcessSwimmingResistance and ProcessEffects are left in asm.

**Learned:** PC's classes are smaller than Android's: CTaskSimplePlayerOnFoot has no edge or climb members (0x1c bytes)
and CTaskSimpleSwim has no m_nLastParticleTime (0x64). PC's CPed::SetMoveState is out of line, but this file stores
m_eMoveState directly in most places. CPad's SetInputOccured and InputHowLongAgo are out of line on PC (CPad__SetTouched,
CPad__GetLastTouched), which now have Android-named second labels. The swim AI's target ranges are named constants in
.rdata, and its move-speed multiplier a static in .data. The two shapes in symptoms/.

**Decided:** CPedIntelligence::GetTaskFighting returns CTaskSimpleFight * as Android's does, so conversations.csv's alias
row follows the new decoration. Two PC-only CPad functions the first-person aim reads (540dc0, 540e20) are declared with
their placeholder names, as Android has nothing like them.

**Next:** the big functions, ProcessPlayerWeapon first. For the drafts: what keeps GetRandomNumberInRange out of line in
this file, and what makes cl keep 0 in a register through Swim's ProcessPed.
