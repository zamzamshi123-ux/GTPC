# A header move is paid by Android's classes in a header the same units read, after every unit's key

Family: tools

**Symptom:** a backed header change (here CTaskComplexLeaveCarAndDie's constructor, Clone and GetTaskType inline in
TaskCar.h, as Android's are, for #3751) flips a count-fragile function (Camera.cpp's 51a740), and header-pool.py offers
only a few one-symbol `add`s in that header, too few to pay it. The change cost 10 symbols ahead of every Camera.cpp key
(`il-dump.py src/Game/Core/Camera.cpp --grep 'gHCM|gHandShaker|TheText|BUSTED'`: gHCM 14 to 24 mod 64), and 51a740 keeps
only with gHCM at 0-2 or 7-19.

**Try:** pay in another header that the same fragile units read, with whole classes Android's header has and ours
lacks. A unit's keys see the move and the payment together, so what counts is M + P mod 64 in each unit. An in-class
class like Android's TaskAnims.h ones (constructor with an initialiser list and a string, inline Clone and
IsInterruptable) costs 34 symbols. The five TaskAnims.h classes ours lacked (CTaskSimpleHitFromBehind, HitWall,
HailTaxi, HailTaxiAndPause, Detonate: 170) and six bodiless declarations from Android's TaskGoTo.h, TaskAnims.h and
TaskCar.h (9) made P = 179, so M + P = 189, -3 mod 64: gHCM at 11, and the build matched. Measure each candidate's cost with il-dump on one key rather than trusting a table: header-pool's costs
are for bodiless declarations. Then measure the key of every other fragile unit the headers reach. A key declared
ahead of the payment's header sees the move only if the move is ahead of it too. PedGroup.cpp's key (CTaskComplexSequence's
constructor, in TaskBasic.h) comes before TaskCar.h, TaskAnims.h and TaskGoTo.h but after Task.h. So replacing Task.h's
`ABORT_PRIORITY_*` defines with the anonymous enum in CTask that the DWARF has (Task.h:195, 4 symbols) put that key
from 3 to 7 mod 64, outside its 0-5, and 5f8180 flipped. The same 4 symbols in TaskAnims.h would have been free for
PedGroup.cpp.
