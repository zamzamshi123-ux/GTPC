# Header inlines that touch a file's statics first put them last of its plain globals, so zero-initialise the ones the original has after them, and a matching exe doesn't prove the order

Family: data

**Symptom:** a header's inline bodies were kept out of the header, in the files that call them, with a tag saying
that in the header they'd move a file's `.bss`. Under the maintainer's 2026-11-24 ruling, inlines outside their own
header stay tagged ([CONTRIBUTING.md](../../CONTRIBUTING.md)), so the tag is debt. Moving the bodies home changes the
`.bss` order, and build.py may still say `matches`.

**Try:** move the bodies home, and give a zero initialiser (`= 0`, `= false`, `= NULL`, `= {0}`) to every global the
original places after the touched statics, defined in the original's address order. Under `/Yu`, plain globals come
out in the reverse of the order they're first touched, and an in-class body in a header the unit reads (not one in the
precompiled header) touches its statics before the .cpp's definitions
([decompiling.md](../decompiling.md#the-original-was-built-with-a-precompiled-header)). So the touched statics always
come last of the plain globals. Zero-initialised globals come after the plain ones, in definition order
([11-20-1342](2026-11-20-1342-under-the-precompiled-header-zero-initialised-globals-follow-the-plain-ones-in-definition-order.md)).
Together they give any order where the touched statics sit just before the zero-initialised run.

inl (#4063) moved `CGenericGameStorage::GetSlot`, `GetSlotPC`, `GetSlotFileNamePC` and `GetSlotSaveDatePC` into the
class in GenericGameStorage.h (GenericGameStorage.h:82-91), where libGTASA's DWARF declares them (its lines 140 and
202-204), and dropped the copies in Frontend.cpp, PCSave.cpp and GenericGameStorage.cpp. That closes #3382.
GenericGameStorage.h isn't in src/Game/precompiled.h, whose comment says why. The bodies touch `ms_Slots`,
`ms_SlotFileName` and `ms_SlotSaveDate` first. The original's `.bss` (c15f60-c16f18) has `ms_SlotSaveDate` and
`ms_SlotFileName` right after the four untouched plain globals, then 14 more, from Android's `SlotSaveDate` through
`ms_Slots` to `ms_bLoading`. Those 14 now have zero initialisers, in that order (GenericGameStorage.cpp:29-52), as plain
notes (the maintainer's class K for zero initialisers the `.bss` layout needs, #3296). Fewer don't work: every global
after the touched ones has to follow them. The object's `.bss` is the original's order and size (0xfb8 bytes), and the
original's copies 572eb0, 619020, 619030 and 618cf0 still match. No count-fragile unit reads the header.

**A matching exe doesn't prove a `.bss` order.** unr (#4058) tried the same move without the initialisers. build.py
still said `matches`, but `try-func.py --all` failed `C_PcSave::PopulateSlotInfo` (619140): its `ms_SlotSaveDate`
relocations at +26 and +51 had landed on `SlotSaveDate`, Android's unused global, which has the same `[8][70]` size.
The two arrays had swapped places, and their identical sizes hid it from the exe's hash. Only the relocation names
caught it. Check a `.bss` change with `try-func.py --all` or the kept object's symbol table, not the hash alone
([11-21-2238](2026-11-21-2238-try-func-doesnt-check-a-data-sections-size-or-where-a-global-lands-in-it-so-read-the-kept-object.md)).
