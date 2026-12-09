# 2026-11-18: name KillCriminal's police-car cleanup settings

**Done:** #3083 replaces three literals in
`CTaskComplexKillCriminal::~CTaskComplexKillCriminal` (`68bf30`) with existing
header enums. DrivingMode uses `CAutoPilot::DRIVINGMODE_AVOIDCARS`, Mission
uses `CAutoPilot::MISSION_CRUISE`, and the status comparison uses
`STATUS_SIMPLE`.

**Learned:** The supplied armv7 libGTASA DWARF independently declares those
enumerators at offsets `4b64ad`, `4b62ff`, and `2639b5`, with values 2, 1,
and 2 respectively. The whole TaskPolice unit compares with zero failures.

**Decided:** Use the existing names without adding declarations or changing
control flow. This cleanup does not accept another nonmatching function.

**Validation:** The compact and patched matching executables have SHA-256
`23343eaae1b8ec1091477333cd21c0f59ffcb25fc0e617403c89406379362419` and
`7764d0fece149d9d05e914b3155bead47e248ddbdd6b8bbc079b9eff0604b99c`.
The accepted-function check reports zero failures. Its VC10 side was skipped
because `deps/vc10` is unavailable in this checkout.
