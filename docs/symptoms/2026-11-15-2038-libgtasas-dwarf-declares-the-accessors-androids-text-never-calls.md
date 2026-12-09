# libGTASA's DWARF declares the accessors Android's text never calls

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: calls

**Symptom:** an unreferenced getter copy still in asm (`mov eax, [esp+4]; imul eax, 46h; add eax, offset array; ret`,
`mov al, [ecx+0D1h]; ret`) sits among a file's inline copies, and no function in Android's header or text has its body:
Android reads the member or the array directly where the copy's user should be.

**Try:** list the class's declarations in libGTASA's DWARF (`llvm-dwarfdump --debug-info`, the `DW_TAG_subprogram`s with
`DW_AT_declaration` in the class, with their `DW_AT_type`): the clang build keeps every one, called or not. Then look for
the declaration's `DW_INL_inlined` instance in the stub's own compile unit; its `DW_TAG_inlined_subroutine` has a
`DW_AT_call_line` that names the caller. `CGenericGameStorage::GetSlotSaveDatePC` (GenericGameStorage.h:204) is inlined
at GenericGameStorage.cpp:109, the CU's first function, `GetSavedGameDateAndTime`, where Android's text reads
`ms_SlotSaveDate[SlotNumber]`. Written as a call, 618cf0 matched. `GetSlotPC` (202, returning `int32 *`) has no instance
in libGTASA but is the only declaration with 619020's body (`&ms_Slots[i]`); `CPedIntelligence::GetRecordedEventForScript`
(1480, `uint8`, the counterpart of `RecordEventForScript`, which writes `m_iHighestPriorityEventType` at 0xD1) is 470090.
A list of every CU's inlined declarations that our object doesn't emit is a short worklist for a file's stubs.
