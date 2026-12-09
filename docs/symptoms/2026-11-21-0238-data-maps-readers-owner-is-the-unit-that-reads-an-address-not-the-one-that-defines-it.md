# data-map's `readers` owner is the unit that reads an address, not the one that defines it

Family: tools

**Symptom:** `data-map.py` gives an unplaced item to one unit with the evidence `readers`, and that unit has no
definition there in Android or libGTASA. data-map gave b9b254-b9b7d0 (0x57c bytes) to Camera.cpp.

**Try:** check the owner by the definitions, start plus size, before taking the item: the `readers` owner only says
that all the placed code whose relocations point into the item is one unit's. b9b250-b9b7d0 is World.cpp's
`CColPoint gaTempSphereColPoints[32]` (Android's World.cpp:3265, 32 x 0x2c); World.cpp and Camera.cpp read it through
its base (config/aliases sends it to `unk_b9b250`), and Camera.cpp also reads `gaTempSphereColPoints[0].GetPosition()`
and `GetNormal()` at fixed addresses inside it, which got labels of their own and so made a separate item that only
Camera.cpp reads (datU, #3646, [journal](../journal/2026-11-21-0115-datU-world-colpoints-and-the-unknown-owners.md)). World.cpp
placed the whole array at Android's place. The reverse also happens: a reader can be missed. font.cpp's
`foreign_table` (8d5bd8) was data-map's `count` with no reader, because font.cpp reads it as `foreign_table[a - 128]`,
whose relocation points 0x100 before the table, outside the item (datD, #3651,
[journal](../journal/2026-11-21-0130-datD-rdata-foreign-table.md)). Labels inside arrays are also why the `count` status
misleads ([11-21-0120](2026-11-21-0120-data-maps-count-status-can-be-wrong-an-unnamed-label-is-often-an-array-or-struct-element-read-at-a-fixed-address.md)).
