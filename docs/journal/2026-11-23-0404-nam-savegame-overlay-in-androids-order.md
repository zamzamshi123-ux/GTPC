# 2026-11-23: #3750 (nam) savegame_overlay.cpp in Android's order, LoadDataFromWorkBuffer not a template

**Asked:** why savegame_overlay.cpp keeps 27 of its 77 functions out of place with no better order from reorder.py
(ovl, #3876), and a fix with evidence.

**Found** ([symptom](../symptoms/2026-11-23-0404-a-template-inlines-callers-come-out-after-the-units-other-functions-where-a-plain-inlines-dont.md)):
compiled with `/Zd` (scratch copies in build/nam, the file's folder on the include path), the object put every
function that calls `CGenericGameStorage::LoadDataFromWorkBuffer` after the others, while their Saves came out at
once. GenericGameStorage.h had it as Android's `template <typename T>` wrapper, and cl 13 compiles a template's
instances at the end of the unit, so each caller waited for the end. The original has the Loads in place (CObject::Load
at 5d2870 right after CObject::Save, CStreaming::Load at 5d29e0 after its Save...), so PC's wasn't a template, as PC's
SaveDataToWorkBuffer isn't (5d1270, called directly).

The same scratch file, with the wrapper's body unchanged but not a template: 17 of 77 in the file's order, 11 in
address order, and 2 in Android's definition order. reorder.py hadn't found that order because two items had been
moved down with the functions that use them (`extern int8 gbCineyCamMessageDisplayed;` above
CSimpleVariablesSaveStructure::Construct, the `OBJSAVE_*` defines above CObjectSaveStructure::Extract), and it doesn't
move a function above an item declaring a name it uses.

**Done:** LoadDataFromWorkBuffer is a plain inline of `void *`, with a comment giving the evidence, and
savegame_overlay.cpp's definitions are in Android's order, the two items back where Android has them (the `extern` above
CSimpleVariablesSaveStructure::Construct, the defines above CObjectSaveStructure::Construct). The file's lines are the
same (a permutation, blank lines aside). Every caller's bytes are the same (`try-func.py` 0 failed for the file,
GenericGameStorage_overlap.cpp, GenericGameStorage.cpp and PCSave.cpp), and GenericGameStorage_overlap.cpp, the header's
other user, stays at 0 of 16. `reorder.py --dry-run` then gives 2 of 77, no better order.

**Counts** (`link7.py --compare`, before on d19fdbd04, after rebased on 31935e787): functions out of place 842 to 817 of 11810, in 147 of
470 objects both times (savegame_overlay.cpp still has its 2); COMDATs from another object 7 of 16173; `.text` objects
laid out as the original's 659 of 880; by input section group `.rdata` 274 of 336, `.data` 216 of 218, `.bss` 239 of
241, all unchanged. No byte changed under ld, and every gate passed, with `gen-ide.py --check`.

**Left:** CRadar::Load and CEntryExitManager::Load come out in the first pass, where the original holds them to the
second (5d53c0, 5d55c0, among TheScripts' and IplStore's). Both call `CEntryExitManager::GetEntryExitPool().GetSlot()`,
a member of the CPool class template, and the original's first function in the object is GetEntryExitPool's inline
copy (5d1b70), so which of CPool<CEntryExit>'s members the original had instantiated before them is the lead.

**Learned:** a caller of a function template waits for the end of the unit under `/O2` (whether a class template's
members do the same isn't measured); the original's order can show where Android's template wasn't PC's. And reorder.py's "no better
order" can mean a stranded declaration, not a held function.
