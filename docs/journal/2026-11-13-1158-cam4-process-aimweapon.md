# 2026-11-13: cam4: Process_AimWeapon matches

**Done.** `CCam::Process_AimWeapon` (521500, 6 bytes off) matches and is accepted (#26), in a pull request of its own,
as its accept needs `CWeapon::ms_fExtinguisherAimAngle` declared in Weapon.h for the matching build too, and that flips
the Stats.cpp (#1259) and PedGroup.cpp (#1602) pads.

**Learned.**
- The join's `fstp fAimAngleAlpha` behind the `test` of ResetStatics was Android's `DEGTORAD` in the melee arm, which the
  draft had written out as `x * (PI / 180.0f)`: the macro's outer brackets leave the pseudo-instruction that the other
  arm's `CMaths::ATan` leaves, so both sink into the join and the store waits for it
  (docs/symptoms/2026-11-13-1158-a-joins-float-store-*).
- try-func's two `data ... differs` lines, which the draft had all along, were real: AIMWEAPON_SETTINGS's 35 and 70
  degree limits are one ulp under Android's literals (`DEGTORAD(35.0f)`, `DEGTORAD(70.0f)` give the bytes), and the gap
  after ACQUIRED_FREEAIM_STATIC_LIM_B is where the original and Android define fTestShiftHeliCamTarget,
  CAR_FOV_START_SPEED and CAR_FOV_FADE_MULT (docs/symptoms/2026-11-13-1158-data-that-differs-past-*).

**Decided.** `float StickAlphaOffset = 0.0f;` is tagged FAKEMATCH (#2216): nothing in the asm shows the zero, and
without it AlphaSpeed's blend has its terms the other way (14 bytes). Tried in its place: the mouse arm writing through
the Stick*Offset locals, the two declarations swapped, the blend's terms and factors in every order, the two copies
after the blends swapped, Android's uninitialised `nAimType` with its ternary. The pads aren't touched: with Stats.cpp's
`D0` and `D1` gone and PedGroup.cpp's pad at 30 (two fewer each, as the declaration is two symbols) the build matched
here and the other three gates passed.

**Pins.** The Weapon.h declaration moves all four numbers up by two: TheText 29 to 31, the BUSTED string 17 to 19,
gHandShaker 45 to 47, gHCM 11 to 13. The accept itself and the three floats' move leave them alone (they sit after
ProcessArrestCamOne and after the pins' declarations). ProcessArrestCamOne, Process_DW_HeliChaseCam and
Process_DW_CamManCam still match; HeliChaseCam has 6 more of room upwards now.

**Android.** AIMWEAPON_SETTINGS's `0.6108653f` and `1.2217306f` are worth checking against Android's binary: if its
bytes are 0x3f1c61aa and 0x3f9c61aa too, the source had the angles in degrees.

**Next.** Process_Editor (50f3f0), then the large drafts, each first against Android's declarations.
