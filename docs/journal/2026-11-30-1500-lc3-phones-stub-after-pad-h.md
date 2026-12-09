# 2026-11-30: phones.cpp's stub after Pad.h, phones.h after the stub (#4475)

**Done:** phones.obj's four copies out of order (CAnimBlendAssociation's SetFlag, ClearFlag, GetBlendAmount and
SetBlendDelta, 453e00-453e30) are in place. The original's run is Pad.h's DisableControlsPhones and
EnableControlsPhones (453dd0, 453de0), the stub (453df0), then those four, then PhonePickUpCB (453e40). phones.h
includes AnimBlendAssociation.h, and phones.cpp included it first, so its copies came ahead of everything. Now the
stub is defined right after Pad.h's include line, and phones.h and AnimBlendAssociation.h follow it (include and
definition order fitted to the original's layout, untagged, with a comment: maintainer's ruling 2026-11-28 12:43Z).
The stub is renamed by the naming rule: `EmptyPhonesFunction`, "real name unknown ... (was nullsub_234)", as
streaming's and Frontend's stubs are (config/matched's symbol with it). Same bytes.

Measured on main 0bee3cb44:

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too) |
| copies out of order (seq2) | 76 in 19 objects | **72** in 18 |
| own functions out of place | 0 | 0 |
| LINK 7 image (`--link-only --link7`) | 5,723 bytes differ | **5,651** |
| `.bss` (bssdump) | | 0 of 473 objects differ |

`count-windows.py --shifts -2:2 --check config/count-windows.csv` passes (phones.cpp has no count-fragile function;
its includes are the same set).

**Learned:**
- Putting Pad.h and the stub ahead of every include (phones.h third) puts the copies in place too, but sends
  CPhoneInfo::Update (454340) ahead of Initialise and FindNearestFreePhone (own 1 out). Pad.h at its own line, with the
  stub and phones.h after it, keeps the own order.
- script.obj's nullsub_238 (4650e0): made to wait a pass (a call to an empty inline defined after it), it joins the late
  run, but only after every copy of it; placed right before CMissionCleanup() it comes after CStuckCarCheck() (4652a0),
  so CDecisionMakerTypes() and CStuckCarCheck() go out instead (script 4 -> 3, an invented call). Anywhere else in
  script.cpp the held stub comes after CMissionCleanup(). Not landed.
