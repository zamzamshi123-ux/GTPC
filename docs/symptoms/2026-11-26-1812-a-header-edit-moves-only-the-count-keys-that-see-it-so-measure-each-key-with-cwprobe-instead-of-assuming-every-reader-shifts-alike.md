# A header edit moves only the count keys that see it, so measure each key with cwprobe instead of assuming every reader shifts alike

Family: tools

**Symptom:** il-dump shows a header edit shifting every symbol after it by -N, in every unit that reads the header.
The pass then takes -N as each fragile unit's shift and looks for a payment that fits all their rooms. gpd's TaskCar.h
trial (#4204's pass) did this. It moved both `CTaskSimpleCarDrive::IsBopping` and StopBopping out of the class, into
TaskCar.cpp as `inline` definitions where libGTASA defines them (libGTASA's TaskCar.cpp:6859 and :6908). il-dump
measured -4 for every symbol after the class, from `??0CTaskSimpleCarDriveTimed` on, in Camera, PedGroup, carctrl,
TaskPolice and TaskAttack. Camera's room was -3..+9, so the build failed on 4 bytes of 51a740 at 51ab70-51ab76 (a
register swap). gpd concluded that the payment had to be +1..+13 ahead of Camera's keys and also fit carctrl -19..+5,
PedGroup -3..+2 and TaskAttack -31..+5, so net -3 or -2.

**Try:** measure the keys themselves with crX's `cwprobe --full`, which compiles each fragile unit at every shift and
prints each key's map. A key moves only if it comes after the moved code. tcp moved IsBopping alone (zsrv's scratch
`fm/tcp/v1.patch`) on 60fc4a29b, and only six keys moved, each by 2:

| unit | key | room before | room after |
|-|-|-|-|
| Camera | 518500 | -31..+11 | -31..+13 |
| Camera | 51a740 | -3..+9 | -1..+11 |
| Camera | 51b120 | -8..+32 | -6..+32 |
| Camera | 51b850 | -9..+27 | -7..+29 |
| EventHandler | 4c2610 | -9..+32 | -7..+32 |
| train | 6f8170 | -5..+32 | -3..+32 |

PedGroup's 5f8180, carctrl's 430050, TaskAttack's 6240b0, TaskPolice's and every other key kept their maps exactly
(tcp's `v1-cwprobe.log` against aud88's on the same main). So PedGroup, carctrl, TaskAttack and TaskPolice read
TaskCar.h, but their keys don't see its tail. The cost per inline moved is -2 at the keys that do. The full move (-4)
fails only at Camera's 51a740, by one symbol. It needs +1 ahead of Camera's keys, and every other room has at least +1
upward.

aud86 saw the same thing with a non-precompiled header. Under #4202's edits the rooms agreed with pay's base map
shifted by -1 everywhere except a few isolated marks, in the units whose keys sit in the precompiled header (4e6f60,
51b850, 710d50).

**What landed** (ibp, #4207): IsBopping alone, as an `inline` definition right after GetPedsBopInfo (main's
TaskCar.cpp:3320-3325, libGTASA's :6859, Android's TaskCar.cpp:3135). Its copy is at the original's 63c8e0, between
GetPedsBopInfo's (63c8b0) and UpdateBopping's (63c900). TaskCar's own plus copies go from 11 to 10 of 271, with the same
bytes and link7 37. StopBopping stays in the class with a comment (main's TaskCar.h:148-151), untagged: a body in its
own header is readable (aud85, #4197). Rooms after #4207: Camera -1..+11, EventHandler -7..+32, train -3..+32, the rest
as before.

**No backed +1 in TaskCar.h** (tcp). Class by class (`fm/tcp/cdiff.py`: name and arity, functions, data members,
statics), ours has every member libGTASA's DWARF TaskCar.h declares, except mobile's Serialize and CreateTask. Both have
the same 31 classes. Android's TaskCar.h adds 58 rows, all mobile ones, and its extra includes aren't in the DWARF's
include set. All 72 of libGTASA's non-mobile TaskCar.h header inlines are already in our classes, and every PC symbol of
a TaskCar.h class is declared. The declarations left are PC-absent ones (GetTargetDoor, GetTargetPed, both GetVehicle,
two GetTargetVehicle, HasAchievedTarget), which are -1 reserve, the wrong direction. Moves inside TaskCar.h are net 0
at every key. So StopBopping's move needs a backed +1 elsewhere, ahead of Camera's keys.
