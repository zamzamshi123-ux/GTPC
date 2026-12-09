# A byte cast on a masked compare narrows the and in VC6

Family: data

**Symptom:** in RenderWare (VC6) code, the original tests two bits as `mov edx, eax; and edx, 3; cmp dl, 3` (a dword
`and`, a byte `cmp`), where ours has `mov dl, al; and dl, 3; cmp dl, 3`. With registers masked the two look the same, so
a masked diff misses it.

**Try:** drop a `(RwUInt8)` cast round the masked value: `(bits & 0x3) == 0x3` gives the original's dword `and` (VC6
still narrows the compare itself). With the cast, VC6 kept the dword form in one loop and narrowed it in the other.
Fixed both three-colour tests in 81f360 RwD3D9RasterStreamReadDDS's DXT1 alpha scan, where rwcore.lib's SDK object has
the same bytes as the exe.
