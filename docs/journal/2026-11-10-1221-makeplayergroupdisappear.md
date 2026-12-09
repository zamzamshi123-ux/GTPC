# CPlayerPed::MakePlayerGroupDisappear matches

60a440 is listed in config/functions.csv as `CPed__SaveGroup`, unit Ped.cpp, but its asm label is
`_ZN10CPlayerPed24MakePlayerGroupDisappearEv` and it sits right before `MakePlayerGroupReappear` (60a4b0), which
PlayerPed.cpp already matches. Translated from Android's `PlayerPed.cpp` into src/Game/Peds/PlayerPed.cpp, next to
Reappear, with the member loop's bound as 7 as Reappear has it; it matched first time.

The other two Ped.cpp leftovers, `CPlayerPed::GetWantedLevel` (41be60) and `CPed::IsWearingGoggles` (479d10), are inline
copies that no compiled object emits yet, so they stay in asm.
