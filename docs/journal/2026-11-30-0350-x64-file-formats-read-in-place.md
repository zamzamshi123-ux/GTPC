# 2026-11-30: the file formats read in place (#4421, class E)

**Done:** the game reads some of its data files straight into structures that hold pointers, so on a 64-bit build the
file's 32-bit fields land in the wrong places. Under `GTA_PORT` each one now reads PC's 32-bit layout and widens it,
as Android's arm64 build does:
- **Col files** (CFileLoader::LoadCollisionModelVer2/3/4). The models' array pointers are 32-bit offsets in the file:
  CColModelFile's pointer members are `COLFILE_PTR(T)`, which is `T *` to the matching builds and `UInt32` to the
  ports, and the relocation is done in `u_native`. `static_assert`s check PC's 92, 88 and 76 bytes.
- **The col link pointer** (CCollisionData::Set/GetLinkPtr) is aligned to a pointer's size. The triangle planes'
  allocation keeps room for it at an 8-byte boundary. Android aligns to 8 but keeps the 10 spare bytes, which can be 5
  short.
- **nodes*.dat** (CPathFind::LoadPathFindData): PC's 28-byte nodes are read into `CPathNodeSerialize` (Android's) and
  copied node by node.
- **Binary IPLs** (CIplStore, both loaders): the header's 32-bit offsets are read field by field into a local
  CIPLFileBinaryHeader (`ReadBinaryIplHeader`).
- **GXT key arrays** (CKeyArray::Load): PC's 8-byte entries are read into CKeyEntry one by one. The relocation in
  `Update` is done in `u_native`.
- **The breakable plugin** (BreakableStreamRead/Write): the stream holds a 32-bit presence value and PC's 0x34-byte
  header, `BreakInfo_tSerialize` (Android's).

Each file compiles with `modern.py --x64` and as an i386 port (`-DGTA_PORT`). The matching builds compile none of it.

**Next:** class G (asm: RenderWare's `.asm` maths, the `__asm` in cpuext.c, ssematml.c, the skin blenders, osw.cpp and
d3d9device.c), then C (narrowings).
