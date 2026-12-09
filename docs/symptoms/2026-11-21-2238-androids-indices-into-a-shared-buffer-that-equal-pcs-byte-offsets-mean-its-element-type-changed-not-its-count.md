# Android's indices into a shared buffer that equal PC's byte offsets mean its element type changed, not its count

Family: data

**Symptom:** a buffer several units share has one type in libGTASA's DWARF, and PC's size doesn't fit it.
`PC_Scratch` is `int PC_Scratch[16384]` in the DWARF (osw.cpp:142), which is 64 KB. PC's is 16384 bytes, c8e0c8 to
c920c8, and MemoryMgr's scratch heap over it is that long. nmx (#3754) kept the DWARF's element type and cut the count:
`int32 PC_Scratch[4096]` (osw.cpp:87). That made every user's index a quarter of Android's. entryexits has
`&PC_Scratch[64]` where Android has `[256]`, and ClothesBuilder has `[256]` for Android's `[1024]`.

**Try:** before you trust the DWARF's element type, check every user's index against PC's addresses. aud19 (#3761)
found that at four sites Android's index is PC's byte offset:

- Renderer's `(EntityInfo *)&PC_Scratch[24]` and `[8192]` (Android Renderer.cpp:1563, 1568) are ours
  `(EntityInfo *)PC_Scratch + 3` and `+ 1024`, with an 8-byte EntityInfo;
- ClothesBuilder's `&PC_Scratch[1024]` (Android :1330);
- entryexits' `&PC_Scratch[256]` (Android :1261), which is c8e1c8, 256 bytes in.

So a byte array with Android's text gives those sites exactly. The 16384 is the byte count, kept when the element
type changed between the revisions. CollisionPlugin is the exception: it reads `PC_Scratch[0]` as a tag and passes
`&PC_Scratch[8]` as ints (CollisionPlugin.cpp:70, 92), so a byte definition needs another spelling there. osw.cpp's
note now gives both readings. `uint8 PC_Scratch[16384]` with Android's indices is a lead. The bytes can't decide, as
every site compiles to a constant address either way.
