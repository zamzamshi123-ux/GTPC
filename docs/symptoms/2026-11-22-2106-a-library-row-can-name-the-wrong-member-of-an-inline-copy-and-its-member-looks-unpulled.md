# A library's code row can name the wrong member's copy of an inline, and LINK seems not to pull that member

Family: tools

**Symptom:** `link7.py --compare` says LINK pulls fewer of a library's members than the original has, and the members
it "misses" have only an inline or two in config/libraries/ (D3DX's `anim.obj`, `btri.obj`, `crendertoenvmap.obj` and
`loadxh.obj` with `D3DXVECTOR3`'s operators at 780ff1-7810c0, `cfont.obj` with `??0ID3DXFont@@QAE@XZ` at 7b5183,
`d3dx9dbg.obj` with the static `GetD3DRegValue` at 781898). The build still matches, as every member's copy of an
inline has the same bytes, so nothing showed it. LINK keeps a COMDAT from the first member it pulls that has it, laid
out in that member's section order, and those members were never pulled: the copies were psgpmesh.obj's (its sections
9-19, ahead of its own `c_D3DXPSGPUpdateSkinnedMesh` at 7810c0), cpudetect.obj's (its section 4, ahead of
`_asm_isMMX` at 7818f5) and, for the 3-byte `mov eax, ecx; ret` at 7b5183 and the `F32vec4` copies after it,
arraymath.obj's (sections 3-9, ahead of its `??H@YG?AVF32vec4@@ABV0@0@Z` at 7b51c0), not the d3dxmathsse.obj the row
named either. Likewise asm/'s 008dd0cc, five pointers to D3DX's semantic strings that lib9 couldn't find in any
member, is cfxlprogram.obj's whole `.data` (`_x_rgszSemanticString`: UNKNOWN, COLOR, POSITION, PSIZE, VOID); with it
in asm/, the five strings it named pulled `cpslegacyprogram.obj` and `cfxlprogram.obj` early, among rpworld's own
members (#3752).

**Try:** for a row of a library whose member has no other row next to it, look for the members that define the same
symbol (`llvm-nm --defined-only` over the extracted archive) and give the row the one whose own code comes right
after, with its section number (`llvm-objdump -t`, the `(sec N)` of the symbol). A data run that's all relocations is
found by its relocations' targets: `llvm-objdump -r -j .data` of the members. D3DX went from 54 of 60 members, 42 in
order, to 54 of 54, all in order.
