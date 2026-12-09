# 2026-11-16: asm19, the game drafts skipped as held, where the hold had expired

**Done:** listed the 35 `nonmatching` rows under config/matched/Game and read each chunk issue's latest comments and the
open pull requests (none) at 03:53. Live (activity in the last 6 hours, skipped): 45f380 (zsrv 03:33), 58a330, 70a960,
6ee5a0 and 6e1a60 (zsrv 03:26). Expired holds taken: the audio and script drafts and #300's (zyqvolt's, 2026-11-09 to
11-11), the Automobile drafts (zsrv's 2026-11-11 hold; solo60's 11-14 claim released), Camera.cpp's large functions
(SalihOPP 11-10; 527fa0 released by zsrv's tcam at 03:31) and 6d85f0 (SalihOPP's 2026-11-15 19:20 claim, no comment,
branch or PR since). Taken and worked: 4e7990, 710d50, 6aab50, 527fa0, 6d85f0 (70e1c0 and 70e2d0 claimed, not compiled).

- **6aab50 `CAutomobile::PreRender`: 436 -> 163 masked instructions (284 -> 12 with the frame masked)**, the same
  instruction count as the original. Read off the bytes: the component switch is an if/else chain in its case order
  (symptom 2026-11-16-0428); the buggy's table is PC's {CAR_MISC_B, CAR_NULL, CAR_MISC_C} walked three times, with
  CAR_MISC_D's transmission; the hydraulics test is two flag tests and VEHICLE_TYPE_CAR; the siren's case 407 sets all
  six colours (Android's text); the siren state is masked as it's assigned; the `> 412` fade is an `else if`. From the
  DWARF: the time step multiplied in each gas-pedal arm (symptom 2026-11-16-0429). Unbacked, bytes only: the tow truck's
  `fRotAngle *= -1.0f;` and the combine's `-ATan2` / `fAngX + PI`. The function's four statics changed scope numbers
  with the chain, so their `config/aliases` rows are renamed for the non-matching link.
- **710d50**: its quad loop's scheduler edges are by type (symptom 2026-11-16-0428); five forms that would give the
  colour stores edges were no closer. Note only.
- **4e7990**: an inline helper returning invalidTrack still folds to `mov ax`. Note only.

**Left:**

- 6aab50: the frame (slots from the first float on), the siren zeroes' registers, orien[]'s offset, two x87 orders in
  the tow truck and two scratch turns.
- 527fa0 `CCamera::CamControl`: with the frame masked its gaps are colouring (constants in ebp/ebx/edi, a bool in bl
  against memory); the garage block's statements are already the original's.
- 6d85f0 `CVehicle::FlyingControl`: 46 with the frame masked, all the recorded pPad/nType/temporary rotation.
- 4dfe30, 46b460, 4dd4a0, 42de80, 6513a0: not compiled (heavily probed, colouring gaps recorded).

**Next:** 6aab50's frame: list both sides' slots with `--frame` now that the code is the original's, and look for the
DWARF locals (Red1..Blue2 at line 7179, the dead `pos`, `aWheelDirections`) whose slots or reference counts move it.
