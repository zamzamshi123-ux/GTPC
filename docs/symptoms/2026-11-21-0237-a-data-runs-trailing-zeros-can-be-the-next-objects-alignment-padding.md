# A `.data` run's trailing zeros can be the next object's alignment padding

Family: data

**Symptom:** a file's `.data` run in the original is longer than what the file defines, the extra being zeros with no
label and no reader, so the file looks as if it needs an unknown zero-initialised global after its own. native.c's
`.data` (8d7384-8d7390) is 12 bytes: `rwID_PCD3D9` (9), then 8 zeros.

**Try:** look at the alignment of the next object's section before inventing anything (datE, #3654,
[journal](../journal/2026-11-21-0215-datE-native-id-custompipelinescommon-data.md)). The SDK's own native.obj
(rpworld.lib) has a 4-byte `.data` holding only its static `_Id`, and the next object, d3d9vertexshaderutils.obj, whose
`.data` starts with `D3D9Transform` at 8d7390, has its `.data` aligned `2**4`. The 8 zeros are the linker's padding up
to 8d7390, so native.c defines only what the SDK does:

```c
static RwUInt32 Id = rwID_PCD3D9;
```

and its config/data row is `8d7384,src/RenderWare/world/pipe/p2/mbr/native.c,_Id,12,00`: the padding is counted in
the file's room, as a common's alignment gap is the room of the row before it ([11-21-0055](2026-11-21-0055-a-commons-alignment-gap-is-the-room-of-whatever-the-linker-laid-out-before-it.md)).
The section alignment is in the object's section header (`objdump -h`, the `2**n` column) for an SDK or library
object, and in our own object for a compiled file.
