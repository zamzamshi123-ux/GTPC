# A class template's in-class member calling another template's member waits to the end of the unit, and libGTASA's DWARF has those bodies after the classes

Family: order

**Symptom:** a unit's functions that call a class template's member (CLinkList's `Init`, `Insert` or `Remove`) come
out at the end of the unit, with every function that calls them, though nothing they call is defined later in the text.
ord6's rule ([11-24-1058](2026-11-24-1058-an-inline-that-calls-an-inline-whose-body-comes-later-is-compiled-at-the-end-of-the-unit-and-no-il-releases-its-callers.md))
doesn't show it: `CLink<T>`'s `Insert` and `Remove` are defined in `CLink`'s class, above `CLinkList`. ord8 (#3750) saw
it in Collision.cpp, where `CCollision::Init`, both `CalculateTrianglePlanes`/`RemoveTrianglePlanes` and the three
line-of-sight functions were held (6 out of place), in streaming.cpp (`CStreaming::AddEntity` and `RemoveEntity`) and
in AnimManager.cpp. Only the members that call `CLink`'s waited: `Shutdown`, `GetFirst` and `GetLast` came out in
place. The original's copies in Collision.obj (4160f0-416230) are the constructor, `GetFirst`, `GetLast`,
`CLink::GetPrevious`, `CLink::Insert`, `CLink::Remove`, then `Init`, `Shutdown`, `Insert`, `Remove`: the in-class
bodies first, then the others in their order in the header.

**Try:** read libGTASA's definition lines for the template's members (a specification DIE with a `DW_AT_decl_line` and
no `DW_AT_decl_file` is in the declaration's header; ord8's `spec.py` lists them by DIE offset, so overloads and
same-named members of two classes don't collide). For LinkList.h they're 75 and 87 (`CLink`'s Insert and Remove) and
99-180 (`CLinkList`'s Init, Shutdown, Clear, Insert, InsertSorted, Remove), all after both classes; the existing
":128" and ":140" local-variable cites in our comments fit those bodies. Written that way (`template <typename T>
inline void CLinkList<T>::Init(...)` after the classes), Collision.cpp went to 1 after reorder.py (its three
line-of-sight functions' statics then in the original's address order), streaming.cpp to 1 and AnimManager.cpp to 1,
with the same bytes. Each out-of-class template body costs about 1.6 symbols in every reader and each body-less
member declaration of a class template 3 (+13 for LinkList.h's eight, -3 for `GetNumFree`), so a precompiled header
change like this one is paid with removals in the precompiled headers, where every unit sees the same shift.
