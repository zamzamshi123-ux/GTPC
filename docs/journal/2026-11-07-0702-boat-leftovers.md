# CBoat's bigger functions

`#283`. The constructor, `Render`, `PreRender`, `BlowUpCar` and `GetBoatAtomicObjectCB` match, the last being filed under
WaterLevel.cpp in `config/functions.csv` though Android has it in boat.cpp, next to its only callers.

`Render` matched first time once the colours came before the indices, the cheat index was 27 for Android's 34 and the raster came
from a global. That global, `unk_c228a8`, keeps its label, as Android gets the raster from `gpWaterTex`.

`CDoor` gains a constructor, a memset, which is what CBoat's constructor inlines (docs/symptoms).

Not tried: `ProcessControl`, which needs about fifteen declarations, among them a call to `CStats::GetPercentageProgress` that
Android doesn't have, and `ProcessControlInputs`, whose mouse steering isn't in Android. The sub_6F2C00 group is still unlooked at.
