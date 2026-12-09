# 2026-11-13: cam6: Process_FollowPed_SA matches

**Done.** `CCam::Process_FollowPed_SA` (522d40, 6256 bytes, #26) matches and is accepted, from 1255 bytes (28 hunks) off.
`patched` in config/rewritten.csv, and cl 13 gives the asm's bytes, so a plain accept.

**Learned.**

- cam5 had it down to one cause, the constant 0's live range: in edx from the BetaSpeed blend on in ours, in ecx from the
  join after the fade arms in the original. Making the zero uses ahead of the join non-zero in groups showed which ones
  the range had to lose: with the three ahead of `ClipBeta()` at another value the rest of the function was the
  original's. So the original's range doesn't cross that call, though ClipBeta leaves ecx and edx alone and cl knows that
  of a function it has compiled.
- With ClipBeta's body taken out of the file as a probe the function matched. Android defines it `inline void
  CCam::ClipBeta()`, and with the keyword on our definition it matches too: the call stays a call, ClipBeta is still
  emitted where it was, and the build matches, so no other function of the file depended on knowing its registers
  (docs/symptoms/2026-11-13-1511-*).
- Its data check then failed on `HEADING_TOWARD_PLAYER_BETA_LIMIT` (8cce9c, 0x403de44f): `DEGTORAD(170.0f)`, one bit
  above Android's `2.96705961f`, as with TryToStartNewCamMode's and PEDCAM_SET's angles.

**Decided.** No FAKEMATCH: `inline` is Android's text, and the angle is the data's own bytes (one more for the Android
project's list of decimals that are a bit off).

**Pins.** `il-dump.py --grep 'gHCM|gHandShaker|TheText|BUSTED'` after the accept: TheText 31, gHandShaker 47, gHCM 13,
the BUSTED string 26, as before. `inline` on a definition adds no declaration, and the function is at the end of the
file. Checked against #2279 (Process_FollowCar_SA): its form still matches with ClipBeta inline.

**Next.** Process_M16_1stPerson (it calls ClipBeta too and is unchanged at 147 bytes), Process_DW_BirdyCam,
Process_AttachedCam, CamControl. Other small callees Android marks `inline` are worth a look in every draft whose
differences are scratch registers round a call.
