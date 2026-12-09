# The script's SetCharCoordinates

## Done

- `CRunningScript::SetCharCoordinates` (464dc0, #57) matches.

## Learned

- Android has a switch on the vehicle's type with three identical cases. The original reads the type, then drops it
  with no compare. The switch leaves two compares, and a lone `default:`, a `case` falling into it or empty cases
  before the call all lose the read too.
- An `if`/`else if` chain on `GetBaseVehicleType()` (boat, then bike, then the rest) with the same call in each
  branch gives the original's dead read and no compares.
