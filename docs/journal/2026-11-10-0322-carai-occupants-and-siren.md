# carai.cpp: occupants, leaving the car and making way for a siren (#24)

**Done:** a start on `src/Game/Control/carai.cpp`, from Android's source. `AddAmbulanceOccupants` (`41c4a0`),
`AddFiretruckOccupants` (`41c600`) and `MakeWayForCarWithSiren` (`41d660`) match, and `TellOccupantsToLeaveCar`
(`41c760`) is equivalent: the crack moved it, and only its near `je` and long `push 34h` differ. TaskPolice.h gains
`CTaskComplexCopInCar::SetArrivedAtDestination`, the bit at 0x30 the function sets.

`MakeWayForCarWithSiren` differs from Android's in four places, each from the asm: the pool size is read before the
speed test, the side test isn't kept in `DotProd`, a car facing the siren swaps the swerve it was just given
(`sete; add dl, 14h`) instead of testing the side again, and the moving-away tests read `m_vecMoveSpeed`, with
`CarSpeedX` and `CarSpeedY` used only for the speed (see the symptom file of the same time).

The file's copies of the vehicle pool's `GetSize` (`41cc00`) and `GetSlot` (`41cc10`) come out with it: `GetSize`
matches, and `GetSlot` is equivalent, as the crack moved it and turned its `[edx + eax]` round.

**Next:** the rest of the chunk: SalihOPP's eight, `AddPoliceCarOccupants` and `UpdateCarAI` (both rewritten by the
crack), and the inline copies at `41cc30`, `41cc50` and `4207a0` to `420800`, which this file doesn't emit until
something in it uses them (`UpdateCarAI`, probably).
