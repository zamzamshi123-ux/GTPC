# Two fragile functions whose keys move together can want disjoint windows, so write each window as a range of one key's number and solve for the payment

Family: tools

**Symptom:** a header inline's body should go home under the 2026-11-24 ruling, but the home is a header a
count-fragile unit reads. Paid with a top-of-file shift, one fragile function keeps and another breaks, whatever the
payment's size. In Camera.cpp, `CWeaponInfo::IsThrowWeapon`'s body in WeaponInfo.h (+2) and the other #4061 bodies
(frustum getters +8, `GetMsWheel*` +4, PedIntelligence.h's getters +8) each broke Process_DW_HeliChaseCam (51a740)
or Process_DW_BirdyCam (51b850).

**Try:** write each function's window as a condition on one key's symbol number mod 64, then work out which payments
satisfy all of them. c51 (#4076) found Camera.cpp's three by sweeping pads before gHandShaker (a) and before gHCM (r)
and running try-func on the file (`~/.cache/gtasa-pc/fm/c51/k/sweepAC*.txt`, `sweepC.txt`). On its base gHCM was at
18 and gHandShaker at 41:

- 51a740 keeps when gHCM's number is 7..19, between two of the function's own constants.
- 51b850 keeps when persistantLampPostPosBirdy (42) is no lower than gHandShaker's number and at most 62.
  `CVector::CVector`, a PCH key, sits at 20.
- 51b120 keeps when gHandShaker is 21..63.

A header body adds a to all three of the file's own keys. A payment in Camera.cpp ahead of gHCM adds r to gHCM and to
persistantLampPostPosBirdy, which comes after it, but not to gHandShaker. So 51a740 needs r in -11-a..1-a, and 51b850
needs r in -1..20-a. These overlap only for a of 2 or less, and for a = 2 r must be -1. IsThrowWeapon is a = 2: it
went home, paid with r = -1 (Camera.cpp:456-464). The other bodies (a = 4 or more) would need d >= a-2 symbols between
gHCM's definition and BirdyCam's static, which only a backed declaration there could give, and there's none. They
stay tagged. Moving all eleven in-class (a = 22) and sweeping r over all 64 keeps 51a740 at some r but never 51b850.

c51's payments, each backed:

- **The three 2-player `static const uint32` constants** moved to the DWARF's place (its lines 7701-7703, just ahead of
  `CAM_2PLAYER_COLSWING_*` at 7705-7706; ours Camera.cpp:397-402), +3 ahead of gHCM. An integral `static const` is
  folded and leaves no data, so its definition can move to the DWARF's line without touching the data layout.
- **ProcessDWBustedCam1's `bustedDWFOV2target`** static (Camera.cpp:2689), +2. Its DIE (7044) comes before the
  formals with no location, so it's a function-local static clang removed (#3549), and Android has it (line 5634).
- **SetCameraUpForMirror's `pMat`**, +1 (Camera.cpp:6581). c51 added it as unused, and aud46 (#4079) found the DWARF
  local has a location and made it used; see
  [11-24-1405 (read the location)](2026-11-24-1405-read-a-dwarf-locals-location-before-calling-it-unused-one-with-a-range-is-used-and-the-rows-give-its-uses.md).
- **No `WellBufferMe` prototype**, -7: Android defines it (its line 753) with no prototype, and no call came
  between the prototype and the definition (Camera.cpp:716; the first call is Camera.cpp:2952); see
  [11-22-1800](2026-11-22-1800-a-free-functions-forward-declaration-leaves-nothing-in-libgtasa-so-only-a-call-ahead-of-its-definition-shows-one-existed.md).

3 + 2 + 1 - 7 = -1. Stats 55a780 and PedGroup 5f8180 also read WeaponInfo.h, and each was paid with an include
move (StatsDisplayList.h after PlayerPed.h, TaskBasic.h right after PedIntelligence.h).

So when two windows can't both hold, a top-of-file payment can't help, as it moves both keys alike. Only a payment
*between* the two keys' declarations separates them. On main 21cc504d0 both of Camera's edges were tight: gHCM at 19,
the top of 51a740's 7..19, and persistantLampPostPosBirdy equal to gHandShaker (43). So xpr (#4086) found no room
for any new symbol in a header Camera.cpp reads (Globals.h in place of Camera.cpp's one extern is +1, and 51a740
differs) and tagged 49 such copies `FAKEMATCH (#4061)` (e.g. Camera.cpp:425-428). xpr also found that an `extern` in
a home header, for a global the unit defines itself, leaves the keys after the definition alone (the extern and the
definition together cost one symbol, as the definition did) but moves each key between the two by one: Camera.h's
externs moved gHandShaker +6 and gHCM 0. To read the keys, run `il-dump.py
src/Game/Core/Camera.cpp --grep 'gHCM@|gHandShaker@|persistantLampPostPosBirdy'` against a base worktree.
