# 2026-11-13: cam4: Process_Cam_TwoPlayer_InCarAndShooting matches

**Done.** `CCam::Process_Cam_TwoPlayer_InCarAndShooting` (519810, 2425 bytes off by the count, 16 instructions by a
sequence diff) matches and is accepted (#26).

**Learned.** The second read of the vehicle's matrix pointer was the vehicle written out again through
`CWorld::Players[0].pPed->m_pMyVehicle` for one of the position and the heading
(docs/symptoms/2026-11-13-1257-*). Either one matches; the position has it here. The draft's two workarounds fell away
with it: `pPlayer0`, added for the FOV dot product's x term, and the block round TempSource, added for the frame.

**Decided.** The written-out vehicle isn't tagged: the reload is in the asm and only a second expression gives it.
Which of the two lines had it isn't known. `float RotateCam = 0.0f;` declared at its first use, not first in the
function as Android has it, is tagged (#2239): at Android's place the frame differs (738 bytes). The rest of the
function's differences from Android are PC's own code (the sticks, the clamps, no pad reset) or operand orders read
off the asm, as the draft had them.

**Pins.** `il-dump.py --grep 'gHCM|gHandShaker|TheText|BUSTED'` before and after the accept: TheText 31, gHandShaker 47
and gHCM 13 both times; the BUSTED string 30 to 26 (the function, its statics and TaskAttack.h's include now count
ahead of ProcessArrestCamOne: +124). 26 is inside its window and the build matches, so nothing flips. The string has
19 fewer and 36 more of room now.

**Next.** Process_DW_BirdyCam (51b850) is 84 instructions off by the sequence diff, most of them one frame
arrangement; the four drafts in config/rewritten.csv (TryToStartNewCamMode 9 hunks, FollowCar_SA 24, FollowPed_SA 43,
CamControl 354) need the dual route.
