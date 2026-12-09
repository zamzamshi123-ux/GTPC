# 2026-11-16: lib6, D3DX linked from the DirectX 9.0b SDK's d3dx9.lib (#2745)

**Done:** all of `Libraries/D3DX` (765030-7c45e0, and the exception handler at 848ee2) left asm/, 1,362 files. It's
linked from the user's own `deps/dx90bsdk/sdk/Lib/d3dx9.lib` as lib2 links QuickTime: 1,337 sections of 60 members,
placed by `config/libraries/d3dx9.csv` (1,359 rows), with what they reference outside them pointed at the asm's labels
by `d3dx9-references.csv` (1,130 rows). Done in three batches, each ending in `matches`: 765030-78003b, 78003b-7a0301 and
7a0301-7c45e0 with 848ee2. `report.py` counts 1,361 of 1,361 as imported, outside the figures.

- `tools/library-rows.py` writes both files: from the library's members, the compact exe and the map of a build that
  still has the library's asm. `--only` writes a batch. Nothing in them is by hand.
- Nothing is left in asm. The 4 rows of `functions.csv` that start inside a section with no symbol of the library's at
  their offset (`sub_7ac5d5` and `nullsub_493` in `?intel_D3DXInitFastTable@@YGXPAUD3DXFASTTABLE@@@Z`, `sub_7c3fe5`
  and `sub_7c40b0` in amdmath.obj's one `.text`) get no row, as nothing calls them by those labels. Their bytes are in
  the slot of the section they're in, and `report.py` counts them as imported.
- One label inside a function gets a row of its own, as another file uses it: `loc_781a04`, an unwind action of
  `?IsIntelSSEProcessor@@YGKXZ` (cpudetect.obj, 7819ca) that `eh_funcinfo_6d7c90`'s table names. The library calls it
  `$L52080`, and the row names that.
- Data stays the asm's. That's all of D3DX's `.data`, `.rdata` and `.bss`, the shader assembler's opcode tables, the
  CPU dispatch table `?g_D3DXFastTable@@3UD3DXFASTTABLE@@A`, 637 strings and floats, and the exception tables. 817
  externals map to one label for every member and 313 statics to their member's. Two statics, cassembler.obj's
  `_g_OpcodeIFC` and `_g_OpcodeBREAKC`, are 8 bytes before the label IDA gave (`unk_8793c8`, `unk_879410`). Their
  references are `unk_8793c8 - 8`, and `libraries.py` now takes a label with an offset: the symbol is named
  `unk_8793c8-8` and the script says where that is.
- `package-deps.py` already packs `deps/dx90bsdk/sdk`, Lib/ included, and `extract-deps.sh` unpacks it.

**Learned** ([symptom](../symptoms/2026-11-16-1453-a-librarys-small-sections-match-in-dozens-of-places.md)):

- The members are still one after another, but the archive's order isn't the link's, and the inline functions of the
  headers (`??0D3DXVECTOR2@@QAE@XZ`, `??0IUnknown@@QAE@XZ`) are COMDATs that many members have with the same bytes:
  counting only the sections that match in one place, `d3dxmath.obj` looks like 22 runs, as other members' copies of
  its inline functions match between them. Walking the code works: at each address, take a section that matches there,
  the member of the one before first. Every byte of 765030-7c45e0 is then a section or `0CCh` padding (7 gaps, up to
  63 bytes, before the 64-aligned sections of the AMD and SSE asm objects), in 62 runs of 60 members: `cpudetect.obj`'s
  second is its `.text$x` at 848ee2, and `d3dxmathsse.obj`'s first three sections (`??0F32vec4@@QAE@U__m128@@@Z` and
  the like, which `arraymath.obj` has too) come before `arraymath.obj`'s.
- Many sections match in many places: an empty constructor (`mov eax, ecx; ret`) in 143, a dispatch stub
  `jmp [g_D3DXFastTable + n]` in 71. They're told apart by their relocations, against what the sections that match once
  say is where, then by the asm's label (`_D3DXVec4Cross@16` is the library's own name), then by size. The walk is done
  again with what the last one placed until it changes nothing.
- The exe has some functions twice, with the same bytes: `??0IUnknown@@QAE@XZ` is matched at 4dc1b0 in the game's
  AEDataStream.cpp, and 780b1b has the same three bytes. A section defining it at 780b1b links twice, so a section
  whose externals the rest of the build defines goes after the others.
- ld's map drops one leading underscore: `_ZdlPv` shows as `ZdlPv`, and `__imp__GetModuleHandleA@4` as
  `_imp__GetModuleHandleA@4`. `unk_8d7574` shows as itself. The map's names are checked against asm/'s public labels,
  the libraries' rows and config/labels/ (`IID_IUnknown` rather than the alias name `_IID_IUnknown`).

**Next:** the C runtime (lib5). The D3DX rows don't depend on it: their CRT calls (`_memcpy`, `??2@YAPAXI@Z` as
`_Znwj`, `__ftol` and the rest) go to the asm's labels, which the CRT's rows will define in turn.
