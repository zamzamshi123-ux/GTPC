# CInterestingEvents::ScanForNearbyEntities, 86 bytes off to 4

## Done

- The draft of `CInterestingEvents::ScanForNearbyEntities` (605a30, #55) is 4 bytes off, from 86, in both builds. Only
  iTop's sum is left, which its comment already described.

## Learned

- The original's switch on the ped type lays out the three cases (prostitute, criminal, cop) and then the gang range
  test, which ours put first while it was the `default:`. With the test after the switch, as its own `if`, the cases
  came out in the original's order. Moving `default:` to the top of the switch didn't change it.
- `CEntity *p = pPed; if (inVehicle && vehicle) p = vehicle;` set `edx` to the ped first and loaded the vehicle into
  `ecx` to copy it over, where the original loads the vehicle straight into `edx` and sets the ped only on the other
  path. As an `if` / `else` assigning one or the other, it came out as the original's.
- The switch-as-`if`-chain sweep found this: as an `if` chain the function was 49 bytes off, which pointed at the layout.
