# An include added to the header a unit reads first pulls whole later headers ahead of its key, so Android's includes can pay in either direction

Family: locals

**Symptom:** a header move breaks a count-fragile function whose key is declared partway down its unit's include
list (PedGroup.cpp's 5f8180, keyed on the `CTaskComplexSequence` constructor from TaskBasic.h, PedGroup.cpp:18), and
the DWARF-only declarations left to pay with don't reach it, or reach other fragile units too.

**Try:** Android's own include lists. A header the unit already reads after its key costs nothing there
([11-19-1828](2026-11-19-1828-a-header-only-some-fragile-units-read-pays-them-apart-and-a-unit-can-follow-only-what-precedes-one-include.md)),
but an `#include` of it added to a header read before the key (Events.h is PedGroup.cpp's first include) moves its
whole closure ahead of the key, and a .cpp include moved back below the key takes its symbols out. pay9 (#3693) paid
#2103's last three moves (+5 ahead of 5f8180) both ways, each Android's:

- PedGroup.cpp's TaskGoTo.h back at Android's place after TaskGangs.h (Android PedGroup.cpp:47). It had stood ahead of
  TaskBasic.h, untagged, only for the count: -25 at the key.
- Events.h's `#include "../Task/TaskAttack.h"` (Android Events.h:29): +19 at the key. It also put carctrl.cpp's 430050
  back in its window (0..+32 after).

Measure every candidate with `cwprobe.py --only <unit> --full`; the window moves by minus the key's shift. The single
Android Events.h includes measured that way, each on the tree with the moves and Android's PedGroup order, were Pad.h
+53, PedGeometryAnalyser.h +6, TaskPolice.h +63, TaskCollisionResponse.h +1, TaskSeekEntity.h +33, TaskCar.h +15
(PedGroup keeps, but carctrl and Init_overlay break), TaskGoTo.h +25, TaskAnims.h +13 and TaskAttack.h +19. Android
TaskBasic.h's `#include "GenericGameStorage.h"` (its :15) pulls in windows.h and breaks EventHandler's 4c2610 (in the
precompiled header, GenericGameStorage.h stops 66 units compiling, windows.h's `MoveMemory` against MemoryMgr.h,
[11-21-0831](2026-11-21-0831-pedintelligence-h-and-player-h-in-the-precompiled-header-place-pedintelligence-bss-and-the-build-still-matches-protchecks-constants-follow-no-header-list.md)).
Rooms after (cwprobe `--full`, #3693's tree): PedGroup -4..+1, Stats 0..0, ControllerConfig -2..0, Camera -9..+1,
carctrl 0..+32, Init_overlay -31..+6, EventHandler -31..+10, train -31..+2. Raw:
`~/.cache/gtasa-pc/enum/pay9/evsingles.txt` (zsrv's machine).
