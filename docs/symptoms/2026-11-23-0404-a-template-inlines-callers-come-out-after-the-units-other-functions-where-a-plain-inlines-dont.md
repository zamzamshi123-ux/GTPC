# A template inline's callers come out after the unit's other functions, where a plain inline's don't

Family: order

**Symptom:** a unit's functions that call one small header inline all come out after the rest of the unit, in a second
pass, while the original has them in their places among the others. reorder.py finds no better order, as no definition
order brings them forward. savegame_overlay.cpp (nam, #3750, on 4791757bb): 27 of its 77 functions out of place, every
`Load` (CObject::Load, CStreaming::Load, CGarages::Load...) held back while its `Save` came out at once.

**Why:** they all called `CGenericGameStorage::LoadDataFromWorkBuffer`, which GenericGameStorage.h had as Android's
`template <typename T>` wrapper of `_LoadDataFromWorkBuffer`. cl 13 instantiates a function template at the end of
the unit, so the instance's IL isn't there when its callers are compiled, and under `/O2`, which holds a caller to
inline it, every caller waits for the end. The `Save` side was already a plain function (PC calls 5d1270 directly).
With the same body as a plain inline (`static bool LoadDataFromWorkBuffer(void *pData, int32 size)`), the bytes of
every caller are the same and the Loads come out in place: 27 to 17 in the file's old order, 11 in address order, 2 in
Android's definition order. GenericGameStorage_overlap.cpp, the header's other user, stays at 0 of 16.

**What blocked reorder.py:** two non-function items in the middle of the file, `extern int8
gbCineyCamMessageDisplayed;` and the `OBJSAVE_*` defines, sat right above the functions that use them, which had been
moved down to the end. reorder.py doesn't move a function above an item declaring a name it uses, so it couldn't
bring CSimpleVariablesSaveStructure::Construct or CObjectSaveStructure::Extract back up. Android has both items near
the top, above CSimpleVariablesSaveStructure::Construct and CObjectSaveStructure::Construct.

**Try:** for a unit whose callers of one header function are all held, check whether that function is a template: its
instances are compiled at the unit's end (a class template's members weren't measured). The original's order is then evidence that
PC's form wasn't a template. And before trusting reorder.py's "no better order", look for declarations stranded mid-file
above functions an earlier order moved.
