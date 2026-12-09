# An .rdata object off its address is usually copies out of order, as literals and vtables follow their first user's copy, and LINK 7's .rdata bytes in place hide a swap of pointers

Family: data

**Symptom:** `link7.py --compare` says an object's `.rdata` isn't at the original's address, and the object's
constants look the same: the same float literals and vtables, in another order. On main fdd568c3a four objects were off
(337 of 341 at address).

**Try:** look at the copies that first use each item. cl 13 writes a function's new literals with the function
([11-27-0958](2026-11-27-0958-cl-13-writes-a-units-file-scope-data-in-reverse-definition-order-and-a-functions-literals-with-the-function-so-rdata-order-is-evidence-for-emission-order.md))
and a vtable next to the first function that stores it
([11-26-1438](2026-11-26-1438-cl-13-writes-a-vtable-next-to-the-first-function-that-stores-it-so-an-in-class-constructor-can-misplace-a-whole-rdata-run.md)),
so an inline copy in the wrong place takes its constants with it. rdt (#3750
[7246436168](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7246436168), #4347) found three of
the four were copy order and fixed them with copies-only include lines:

| object | `.rdata` against the original | the copies | the fix |
|-|-|-|-|
| carctrl | `__real@38800100` (1/16383.5f) ahead of `??_7CEventAcquaintancePedHate` (0x44 bytes); a +4 band at 858e70-858f00 | record.h (then carctrl.cpp:14) was parsed early, so CVehicleStateEachFrame's GetSpeedX/GetSpeedY (src/Game/Control/record.h:39-40, the original's 4210d0/4210f0) came ahead of the event constructor's copy (420e70) | record.h between PedIntelligence.h and VehicleModelInfo.h (src/Game/Control/carctrl.cpp:42-46), the only position of every one swept |
| Ped | `??_7CAEPedWeaponAudioEntity` and `??_7CAEPedAudioEntity` swapped (86c2a8/86c2ac, 4 bytes each) | Ped.h reads AEPedWeaponAudioEntity.h first (src/Game/Peds/Ped.h:9); the original has Weapon.h's, PedIK.h's and AEPedAudioEntity.h's copies (5de810-5de980, the last storing 86c2a8) ahead of AEPedWeaponAudioEntity.h's (5de990, 5de9e0, storing 86c2ac) | Weapon.h, PedIK.h and AEPedAudioEntity.h ahead of Ped.h (src/Game/Peds/Ped.cpp:7-10); all three are needed |
| streaming | `__real@38000000` and `__real@3cf5c28f` swapped (858b10) | GetRandomNumberInRange(int, int)'s copy (407180) against ShouldDealerBeStreamedIn's (406e60) | #4345's include order already fixed it (858b10/14) |

aud138 (#3750 [7247796447](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7247796447)) checked every
line copies-only by objdump of the original. `.rdata` objects at address went **338 → 340 of 341**, `.rdata` in place
0x47afb → 0x47b1f, the image 89,953 → 88,842, seq3 214 → 210, and only carctrl.obj and Ped.obj changed (`.rdata` order,
COMDAT order and EH label numbers). Ped.h's own fix (AEPedWeaponAudioEntity.h after AEPedAudioEntity.h) is still
blocked: TaskGangs.obj goes 0 → 13 out of place.

**The fourth is the `.pch`'s.** Radar.obj's 16-byte block of header constants (MAX_HORIZ_MOUSE_ACCEL, HEADER_CONST_3_6,
HEADER_CONST_50 and COLMISSIONMARKER, the last at src/Game/Renderer/specialfx.h:167) sits ahead of RadarBlipSpriteFilenames'
strings, +0x10 from 8665c0 to 86696c. A precompiled constant pulls the unit's plain `.rdata` ahead (#4010's knot), so no
unit line moves it. On 4c3f07902 (doc73) it's the only `.rdata` object off (340 of 341), and the first byte off is 8665c0.

**Don't trust the bytes-in-place figure for this.** link7's `.rdata` in place compares bytes with pointers aside, so
Ped's swap of two pointer-only vtables never showed in it. The objects-at-address count and the LINK 7 image did. A
fix can also cost room: carctrl 430050's count map went from failing 12 of 64 shifts (+4..+6, +17..+25) to 5 (-18..-17,
+4..+6), which aud138 found blocks no pending lever.
