# 2026-11-13: cam6: Process_FollowCar_SA matches

**Done.** `CCam::Process_FollowCar_SA` (5245b0, 6304 bytes, #26) matches and is accepted: cam5 had left it 4 bytes off,
one `fld`/`fmul` pair in the FOV's first speed dot product. It is `patched` in config/rewritten.csv and cl 13 gives its
bytes as the asm has them, so it's a plain accept.

**Learned.**

- The pair follows the numbers C2 gives DotProduct's two reference temporaries, as cam5 found. What numbers them is the
  count of named locals in the whole function: three initialised dummy locals, at the top, the middle or the end of the
  function, give the original's code once the heli shift and both dot products are Android's text
  (`pVehicle->GetMatrix().GetUp() * fTestShiftHeliCamTarget * CarHeight`, `DotProduct(pVehicle->GetMoveSpeed(),
  pVehicle->GetMatrix().GetForward())`). With the draft's forms of those three statements no count from 1 to 8 does.
- The three locals are Android's: `dA` and `dB` for the two tolerance tests, and `bTopCast`, which Android sets beside
  `gTopSphereCastTest` and reads in mobile-only code. `dA` and `dB` without it leave the 4 bytes, `bTopCast` alone 8
  (docs/symptoms/2026-11-13-1448-*).
- An inline getter returning an `int` (`GetVehicleType()`) leaves one symbol per call in that count and one returning
  an `int16` (`GetModelIndex()`) none; an unused getter call and a bare declaration leave none either.

**Decided.** No FAKEMATCH: everything that changed went back to Android's text. `bTopCast` is a local that's set and
never read on PC, which is what Android's source has around its own use of it.

**Pins.** `il-dump.py --grep 'gHCM|gHandShaker|TheText|BUSTED'` before and after: TheText 31, gHandShaker 47, gHCM 13,
the BUSTED string 26. The function and the three headers its draft kept under `NONMATCHING` (Automobile.h, Planes.h,
TaskGangs.h) come after all three pinned functions in the file, and the full build matches with them in.

**Next.** Process_FollowPed_SA's zero register, Process_M16_1stPerson's count (the same kind of sweep, with Android's
`fSensitivityX`/`Y` as candidates), Process_DW_BirdyCam's frame, Process_AttachedCam and CamControl.
