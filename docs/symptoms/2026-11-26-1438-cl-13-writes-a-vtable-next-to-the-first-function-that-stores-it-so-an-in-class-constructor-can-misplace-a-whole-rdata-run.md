# cl 13 writes a vtable next to the first function that stores it, so an in-class constructor can misplace a whole .rdata run

Family: classes

**Symptom:** a class's vtable lands at the wrong address in LINK 7's `.rdata`, ahead of the vtables the original has
before it, and everything after it in that object is shifted. PedIntelligence.obj's `??_7CEntityScanner@@6B@` was a
pick-any COMDAT that LINK 7 put at 86c96c, where the original has it at 86cd40, right after CEventEscalator's
(86cd00 + 0x40), so every object after it was 8 bytes off.

**Try:** find the first function that stores the vtable, and put it where the original has it. cl 13 writes a vtable
COMDAT next to the first function that stores it (vtb). CEntityScanner's constructor had an in-class body, so it came
out among PedIntelligence's head copies of header inlines (`.text` section 44), and the vtable came right after it
(`.rdata` section 45), ahead of every CEvent vtable. libGTASA defines the constructor out of line, at libGTASA's
PedIntelligence.cpp:238, ahead of the destructor (its :249) and Clear (its :255), and declares it at libGTASA's
PedIntelligence.h:101. Android's PedIntelligence.cpp:273 has it out of line too, from Android's own pass b509646
(2026-10-28), before the PC-forms waves. #4194 puts it out of line ahead of `~CEntityScanner` (main's
PedIntelligence.cpp:317). The constructor now comes out at section 735 and the vtable at 736, between
CEventEscalator's vtable (684) and "PedEvent.txt" (794). The original has the constructor's copy at 5ff990, ahead of
Clear (5ff9d0), and the vtable at 86cd40. The vtable's entries are unchanged (5ffa20).

LINK 7 then laid out the rest of `.rdata` as the original's:

| measure (`link7.py --compare`) | before #4194 | after |
|---|---|---|
| `.rdata` bytes in place | 0x1112f (23.73%) | 0x3f37e (87.86%) |
| `.rdata` objects laid out as the original's | 307 of 333 | 308 of 333 |
| section 0003 objects at the original's address | 135 of 343 | 276 of 343 |
| LINK's `.rdata` size | 0x4b290 | 0x4b2a0 |

The import and delay-load directories are at the game's addresses now too. Own functions out of place stayed at 42
(of 11736, as the constructor is an own function now).

This doesn't contradict R8 of [11-26-1001's holds](2026-11-26-1001-cl-13s-holds-forward-calls-hold-callers-an-implicit-member-holds-its-first-user-once-per-constructor-link-and-pass-mates-come-out-in-definition-order.md)
("vtable stores hold nothing"): the storing function comes out where it would anyway, and the vtable follows it.

The move had a count cost. An out-of-line constructor is 6 symbols fewer in every unit that reads PedIntelligence.h
(il-dump: Camera's Process_DW_HeliChaseCam statics 121346 to 121340), which broke 51a740, 5bd830 and 5f8180. #4194 paid
it with three scanner `GetTimer()` bodies back in their classes, +2 each (main's PedIntelligence.h:48, 99 and 151).
The original's copies are the evidence for that payment, not Android: see
[the count-blocked bodies](2026-11-26-1438-a-header-inline-body-goes-where-the-originals-copies-put-it-and-one-the-count-keeps-out-of-its-header-is-tagged-but-check-androids-provenance-first.md).

The next `.rdata` differences start at 858b10 (streaming.obj's `__real` swap, AEWeaponAudioEntity), and PedIntelligence's
head copies in LINK 7 still start 0xe0 early (5fe950 against 5fea30). Kit: `fm/vtb/kit` (rd.py, rdord.py list an
object's sections in emission order with their COMDAT names).
