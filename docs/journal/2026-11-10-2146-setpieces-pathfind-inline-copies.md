# 2026-11-10: setpieces.cpp's and pathfind.cpp's inline copies

**Done:** 11 `sub_` copies, accepted with no source change (#70, #45):

| Address | Name | Accepted from | Next named function, and its unit |
|---|---|---|---|
| 499120 | `?SetActivationAreaMin@CSetPiece@@QAEXVCVector2D@@@Z` | `Game/Control/setpieces.cpp` | `ZN17CTaskComplexBeCopC2EihP5CTask` (4993d0), `Game/Control/setpieces.cpp` |
| 499150 | `?SetActivationAreaMax@CSetPiece@@QAEXVCVector2D@@@Z` | `Game/Control/setpieces.cpp` | `ZN17CTaskComplexBeCopC2EihP5CTask` (4993d0), `Game/Control/setpieces.cpp` |
| 499180 | `?SetGenerationCoors1@CSetPiece@@QAEXVCVector2D@@@Z` | `Game/Control/setpieces.cpp` | `ZN17CTaskComplexBeCopC2EihP5CTask` (4993d0), `Game/Control/setpieces.cpp` |
| 4991b0 | `?SetGenerationCoors2@CSetPiece@@QAEXVCVector2D@@@Z` | `Game/Control/setpieces.cpp` | `ZN17CTaskComplexBeCopC2EihP5CTask` (4993d0), `Game/Control/setpieces.cpp` |
| 4991e0 | `?SetHelperPoint1@CSetPiece@@QAEXVCVector2D@@@Z` | `Game/Control/setpieces.cpp` | `ZN17CTaskComplexBeCopC2EihP5CTask` (4993d0), `Game/Control/setpieces.cpp` |
| 499210 | `?SetHelperPoint2@CSetPiece@@QAEXVCVector2D@@@Z` | `Game/Control/setpieces.cpp` | `ZN17CTaskComplexBeCopC2EihP5CTask` (4993d0), `Game/Control/setpieces.cpp` |
| 499380 | `?GetHelperPoint2X@CSetPiece@@QAEMXZ` | `Game/Control/setpieces.cpp` | `ZN17CTaskComplexBeCopC2EihP5CTask` (4993d0), `Game/Control/setpieces.cpp` |
| 4993a0 | `?GetHelperPoint2Y@CSetPiece@@QAEMXZ` | `Game/Control/setpieces.cpp` | `ZN17CTaskComplexBeCopC2EihP5CTask` (4993d0), `Game/Control/setpieces.cpp` |
| 44cf40 | `?SetCoors@CPathNode@@QAEXMMM@Z` | `Game/Control/pathfind.cpp` | `ZN9CPathFind4InitEv` (44d080), `Game/Control/pathfind.cpp` |
| 44d040 | `?Add@CNodeRoute@@QAE_NABVCNodeAddress@@@Z` | `Game/Control/pathfind.cpp` | `ZN9CPathFind4InitEv` (44d080), `Game/Control/pathfind.cpp` |
| 44d060 | `?RequestPathRegion@CStreaming@@SAXHH@Z` | `Game/Control/pathfind.cpp` | `ZN9CPathFind4InitEv` (44d080), `Game/Control/pathfind.cpp` |

**How they were tied:** Nothing calls these addresses, as every call inlined, so the names come from where they are: each is in a run of inline copies right before (or among) the functions of the file whose object emits it in our build, which is where each file's copies are in this exe; Android's source of that file calls it; and it's the copy that object emits under that name, byte for byte with relocations masked, with no other compiled function giving the same bytes.
