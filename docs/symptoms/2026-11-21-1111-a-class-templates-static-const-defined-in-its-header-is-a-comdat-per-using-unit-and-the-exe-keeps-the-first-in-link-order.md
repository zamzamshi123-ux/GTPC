# A class template's static const defined in its header is a COMDAT per using unit, and the exe keeps the first in link order

Family: data

**Symptom:** unnamed 4-byte floats sit in `.rdata` in several game files' runs (859e30, 85a40c, 85bacc, 86fc28,
870d1c), each in a unit that uses a `CTaskComplexSeekEntity<T>` instance, and one .cpp of ours defines local copies of
the template's constants for itself (TaskGoTo.cpp had).

**Try:** define the template's static data members in the header, after the class, and give each copy a `config/data`
row on the unit that comes first in link order among that instance's users. libGTASA's DWARF has a definition DIE for
each instance in every unit that uses it (script8/9/10, EventHandler, PedGroup, TaskAttack, TaskGangs, TaskGoTo,
TaskPartner, TaskPolice, TaskSeekEntity, train), so they're the header's. cl 13 emits one COMDAT per member per unit
that reads it, and the linker keeps the first. datI (#3694) placed nine this way, the values PC's and AnyMeans' 8.0f
Android's (TaskSeekEntity.h:204-214, :338-341):

```cpp
template <typename T>
const float CTaskComplexSeekEntity<T>::ms_fTargetRadius = 1.0f;
template <typename T>
const float CTaskComplexSeekEntity<T>::ms_fSlowDownDistance = 2.0f;
template <typename T>
const float CTaskComplexSeekEntity<T>::ms_fFollowNodeThresholdHeightChange = 2.0f;
```

The keeper is per member, not per instance: the Standard instance's `ms_fSlowDownDistance` and
`ms_fFollowNodeThresholdHeightChange` are script10.cpp's (859e30, 859e34), and its `ms_fTargetRadius` is
EventHandler.cpp's (85bacc), with no copy of it in script10.cpp's run. RadiusAngleOffset's three are script9.cpp's
(85a40c-85a414), XYOffset's are TaskGangs.cpp's (86fc28-86fc30, slow-down distance, radius, height change in that
order), and AnyMeans<XYOffset>'s `ms_fTargetRadius` is TaskSeekEntity.cpp's (870d1c). The other users need no
row. The definitions cost 0 symbols in every count-fragile unit (cwprobe `--full` rooms unchanged), and crO's
`cwpredict` says "template not modelled" for them, so measure rather than predict.
