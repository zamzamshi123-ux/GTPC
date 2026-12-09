# 2026-11-22: #3752 (lib2) D3DX's pull order under LINK 7.0

**Done:** asm/'s data/008dd0cc.asm goes: its 20 bytes are cfxlprogram.obj's whole `.data` (`_x_rgszSemanticString`,
pointers to UNKNOWN, COLOR, POSITION, PSIZE and VOID, the member's relocations in that order), now a row of
config/libraries/d3dx9-data.csv. Eight code rows of config/libraries/d3dx9.csv named another member's copy of an
inline: 780ff1-7810c0 (`D3DXVECTOR3`'s operators) are psgpmesh.obj's sections 9-19, 781898 (`GetD3DRegValue`) is
cpudetect.obj's section 4, and 7b5183-7b51c0 (`F32vec4`'s) are arraymath.obj's sections 3-9. The build's bytes don't
change (the copies are the same bytes); every gate passed.

`link7.py --compare`, before / after:
- all library members' code: 401 pulled of the original's 408, 361 in its order / 401 of 402, 377 in order;
- D3DX9: 54 of 60, 42 in order / 54 of 54, 54 in order;
- LIBCMT: 218 of 216, 195 in order / 218 of 216, 199 in order; RENDERWARE 96, 93 in order either way;
- names joined by weak externals: 44 / 39; objects whose .text symbols are laid out as the original's: 651 / 656 of 879.

**Learned:**
- A library row whose member has no other row beside it can be another member's copy of the same COMDAT, with the
  same bytes: that member then looks unpulled to `--compare`. The copy belongs to the member whose own code follows it
  ([symptom](../symptoms/2026-11-22-2106-a-library-row-can-name-the-wrong-member-of-an-inline-copy-and-its-member-looks-unpulled.md)).
  None of D3DX's 60 members' code is missing: the original has 54.
- lib9's "no member has those bytes" for 8dd0cc: every byte of it is a relocation, which leaves nothing to compare
  once they're masked; the relocations' targets give the member at once.

**Next:** rwcore's `bapipe`/`baerr` and LIBCMT's order are the objects' references (lib2's other pull requests).
