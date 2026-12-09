# CEventCreatePartnerTask, PedGroup.cpp's copies (#238)

**Done:** six of `CEventCreatePartnerTask`'s functions, the inline copies PedGroup.cpp already emits, compare byte for
byte and are accepted from there with no new source: the constructor (5f6190), destructor (5f6200), `GetEventType`
(5f6260), `GetLifeTime` (5f6270), `Clone` (5f6280) and `AffectsPed` (5f62f0). Their labels were placeholders
(`CEvent_86C6D0__constructor`, `dummy_5F6260`), with the Android names in each file's `public` line.

**Left:** the deleting destructor (5f6300) still has exception handling on one side only; the rest of #238 as before.
