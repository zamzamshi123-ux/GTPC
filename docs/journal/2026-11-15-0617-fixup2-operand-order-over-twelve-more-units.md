# 2026-11-15: fixup2, libGTASA's operand order over twelve more units

**Done**
- Ran `tools/line-diff-fixup.py` over every `matching` function of 40 bytes or more in boat, Bike, Planes,
  RealTimeShadow, specialfx, PlayerPed, Ped, TaskPartner, TaskSecondary, TaskCollisionResponse, TaskCarAccessories and
  TaskBasic (none touched in the six hours before), then compared each statement's arithmetic, calls and conversions
  in column order against libGTASA's rows, wrapped statements included (helpers/fixup2/opord.py, opord2.py; line-diff
  reports those only as `wrap`). Every change below matches, the whole file matches with it, and the full build
  matches:
  - Operand order from the columns: boat's prop alpha `255.0f * (1.0f - MIN(...))`; Bike's spin speed
    `PED_BIKE_SPINFALL_SPEED * (1.0f + GetBikeRidingSkill())`, the lean blend total (Fwd first), the wheelie damping
    `0.9f + MIN(...)`, the wheel offsets `0.5f * (...)`, the reverse-speed tests `1.5 * ...`, the shake
    `0.1f * GetRoughness(...)`; Planes' gear angle `-1.0f + ...` and nozzle `HALFPI * m_nSuspensionHydraulics / ...`;
    specialfx's diamond bob `0.25f * Sin(DEGTORAD(...))`, the bright light alpha `255 * (...)`, the mirror camera
    `-1249.3f + Slide * 6.0f` / `1057.3f + Slide * 3.0f`, PlaceMarker's alpha `(1.0f - 0.65f) * (...)`, the bullet trace
    alpha; PlayerPed's sprint results `fResultMult * CMaths::Max(...)` (Android's text, with the original's Maths.h
    rows), the recruit triangle's scale, the water cover `100 * (... / ...)`, `fTestTargetValue *= ...`, the look timer
    `5.0f * ...`; Ped's fall damage `FALL_HURT_MULT_* * CMaths::Max(...)`, the wobble speed and the ground distance;
    TaskPartner's chat times and the door ratio `m_fDoorStartRatio * (1 - ...)`.
  - DEGTORAD (Android's function-like macro) where a conversion's operations sit at one column: boat, Bike's ctor,
    PreRender and ProcessControlInputs, Planes (also `-DEGTORAD(...)` for the yaw steer), specialfx's SetHeading and
    User3dMarkersDraw, Ped's CanSeeEntity. SetPlayerPadJolt's clamp is Android's `MIN(250.0f, ...)` (one column;
    `MIN(x, 250.0f)` is 46 bytes off).
  - Bike's PreRender fork offset as Android's two statements (4290, 4291).

**Not changed**
- `CBike::ProcessControl`'s two steering-lock conversions are DEGTORAD in the original (one column each), but the
  macro's bracket round the lone load swaps a magnitude's products 0x2ca7 bytes in (6 bytes, 14 with only one); noted
  in place.
- `CPed::CalculateNewVelocity`'s slope blend: swapping its two products matches too, but the first `*` already sits at
  the original's column 43, so the pairing that suggested it was wrong; kept.
- Planes' yaw smoothing (406, every operation at column 20: a macro of unknown name), Ped's gun spin (PC multiplies by
  one RADTODEG constant, libGTASA by 180 and then divides by PI), `CBike::SetupSuspensionLines` (575: the `-` left of
  the product, no form found), CPlane::PreRender's quaternion angles (FAKEMATCH #2371 already), and statement splits
  that would add a local (RemoveStreamedAnims, SetPlayerPadJolt's iLength).
- Literal spellings were changed only where the column gap fits one spelling alone (`255 *`, `100 *`, `1 -`); symptom
  2026-11-15-0617.
