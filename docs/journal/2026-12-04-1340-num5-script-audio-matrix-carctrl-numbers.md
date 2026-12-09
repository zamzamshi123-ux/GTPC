# 2026-12-04: (num5) AEScriptAudioEntity.cpp's, Matrix.cpp's and carctrl.cpp's numbers (#4452)

## Done

- `AEScriptAudioEntity.h`, invented: `NUM_MISSION_DIALOGUE_SLOTS` (slots 0 and 1 hold a line of dialogue each),
  `MISSION_AUDIO_BANK_SLOT_1` and `MISSION_AUDIO_BANK_SLOT_2` (slots 2 and 3, a sound bank each in
  SND_BANK_SLOT_MISSION3 and 4). The 104 PlayMissionBankSound calls' slot argument and the slot range tests use them,
  with the existing `NUM_MISSION_AUDIO_SLOTS` for the `< 4` tests.
- Comments: UpdateParameters' loop times after the last trigger, PlayResidentSoundEvent's start percentages, and the
  0xffff "no event" test.
- Matrix.cpp: comments for RotateX/Y/Z's `tmp[8]` and Rotate's `mat[9]` (the subscripts are the rows' members in
  order).
- carctrl.cpp: a comment next to num1's tuning one for the ints: random chances, frame staggers, one-off speeds and
  counts, and SteerAICarWithPhysicsFollowPath_Racing's link list layout.

## Decided

- `#define`s and existing names only, no new includes. Same bytes.

`tools/bare-literals.py`: AEScriptAudioEntity.cpp 139 → 63; Matrix.cpp and carctrl.cpp unchanged (comments only:
the scan counts commented subscripts and block-commented ints).
