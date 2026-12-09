# 2026-11-07: CPopulation from source, up to ManagePed

**Done:** #245, 41 functions matched and PedCreationDistMultiplier as a draft, one branch off. Most of it follows Android, but for the
removal distances in ManagePed and ManageObject and the tests rewritten by hand (`IsCorrectTimeOfDayForEffect`).

**Learned:** `FindPedMultiplierMotorway` still loads m_bMoreCarsAndFewerPeds on PC, though both ways return 1.0f, and an `if` with two
equal returns gives that load. `CGlass::IsObjectGlass` inlines in ConvertToDummyObject and is a call in ConvertToRealObject, so its
label needed a second name.

**Decided:** the two FAKEMATCHes (#848, #849) stay, as the natural forms were tried.

**Next:** PopulateInterior, CreateWaitingCoppers, AddPed, ChooseCivilianOccupation and the rest of the file weren't tried. PickRandomCar
needs CTheScripts' two model checks declared, and the sub_6xxxxx functions that aren't Android's need a look.
