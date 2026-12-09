# A library's small sections match in dozens of places

Family: tools

**Symptom:** of d3dx9.lib's code sections, an empty constructor (`mov eax, ecx; ret`) matches the exe's D3DX code in
143 places and an `init_*` dispatch stub in 71. The headers' inline functions are COMDATs that many members have with
the same bytes, so counting only the sections that match in one place, `d3dxmath.obj` looks like 22 runs, with other
members' copies of its inline functions between. The archive's member order isn't the link's either. And some functions
are in the exe twice with the same bytes, `??0IUnknown@@QAE@XZ` at 4dc1b0 (the game's) and 780b1b (D3DX's), so the
library's name for the second links twice (`multiple definition`).

**Try:** walk the code from the start, and at each address take a section that matches there (`tools/library-rows.py`):
every byte of D3DX's code is then a section or `0CCh` padding, the members one after another (62 runs of 60 members).
Where several match, take the one whose relocations agree with what the sections that match once say is where, then
the one named as the asm's label is (`_D3DXVec4Cross@16`), then the longest, then the member of the section before,
and never one that defines a name the rest of the build already defines. Then walk again with what that walk placed,
until nothing changes. Read ld's map for the labels with one leading underscore added back where asm/ has the name with
it: the map shows `_ZdlPv` as `ZdlPv`.
