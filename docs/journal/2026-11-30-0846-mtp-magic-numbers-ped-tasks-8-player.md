# 2026-11-30: (mtp) magic numbers: the ped tasks, part 8: TaskPlayer (#4501, part of #4452)

## Done

- `TaskPlayer.h`: 63 defines in commented groups, the player's before CTaskSimplePlayerOnFoot (weapon tuning, idle
  anims, on-foot controls) and the swim's before CTaskSimpleSwim (controls, the AI, anims, resistance, effects); 99
  sites in TaskPlayer.cpp.
- `PLAYER_MOVE_BLEND_ACCEL` (0.07f) is the move blend ratio's step in the fighter, Zelda and swim controls alike, and
  `SWIM_MAX_DIVE_ANGLE` (80 degrees) is both the dive angle's limit and a dive from the idle's start angle.
- `PLAYER_SKATE_LEFT_ANIM`/`RIGHT_ANIM` (11, 12) are the anims of PlayerControlZelda's two unused locals, which
  libGTASA's DWARF names pSkateLeft and pSkateRight; AnimationId's 11 and 12 (ANIM_STD_IDLE_BIGGUN, ANIM_STD_CHAT)
  aren't what they mean, so they're defines.
- Every new name is invented and marked `// real name unknown`: Android has the literals, and libGTASA's DWARF has no
  enumerators for them.

## Decided

- `#define`s only, each the literal it replaces with the same suffix; negative values keep their minus at the use
  site. Nothing from #4516-#4522's open headers is used: TaskPlayer's values are its own.
- Left: blend deltas and the IK call's blend arguments; values already in globals, statics and local consts (the
  sprint, fighter and swim tweaks, fStandUpBlendDelta, TEST_PLAYER_BLEND_RUN_FROM_DUCK_SPEED,
  SWIM_AI_PED_MOVESPEED_MULT); ProcessControlInput's dead `fReturnRate = 0.95f`; PI fractions and `* PI / 180.0f`;
  the half-turn `+ 180.0f`; the bubble chance's `100.0f` percent base; the probes' `2.0f` spacing in the crawl's
  ATan2; sentinels and 0/1.
- For other headers: the stick's `128.0f` range (Pad.h; 82 uses in src/), MeleeAttackJustDown's results 1/3/4
  (Pad.h), and the gravity step `0.008f` (physics).
