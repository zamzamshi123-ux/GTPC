# CEventLeaderEntryExit's inline functions, entryexits.cpp's copies (#36)

**Done:** six of `CEventLeaderEntryExit`'s functions, the inline copies entryexits.cpp emits, accepted from there:
`GetEventType` (43e200), `GetLifeTime` (43e210), `Clone` (43e220), `CanBeInterruptedBySameEvent` (43e280), the deleting
destructor (43e290) and the destructor (43e2b0). The destructor stores the vtable before jumping to
`CEventAreaCodes::~CEventAreaCodes`, so Events.h now declares `virtual ~CEventLeaderEntryExit() {}`, which Android's
header leaves out (symptoms, `an-empty-user-declared-destructor-stores-the-vtable-again`). The full build still matches
with it.

**Learned:** a deleting destructor's `D0` label pairs with `??_G`, not `??1`, which is why a scan by name missed this one
and CDirectory's and CPatrolRoute's.

**Left:** the constructor (43e1c0), which no compiled file emits; the rest of #36 as before.
