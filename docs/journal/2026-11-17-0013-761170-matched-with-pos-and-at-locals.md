# 2026-11-17: 761170 matched, with pos and at locals at the output calls (r761b)

**Done**
- `_rxD3D9VertexShaderDefaultLightingCallBack` (761170) matches the exe and its SDK object (FAKEMATCH #2975), on top
  of #2965 (7 / 0 masked). The output loops' `ltm` locals became `pos` and `at` locals holding the vectors
  (`pos = RwMatrixGetPos(RwFrameGetLTM(...))`), which fixed the last hunk, the point count's bitfield store (desc and
  the count byte in ecx/al where the SDK has eax/cl). One local for both vectors also matches. The draft's dated notes are
  replaced by one note listing the invented parts, all under #2975.
- Checked first: the hunk isn't the round-robin (rothook: the store's desc and count are coloured ranges; only dl is
  a rotor pick), and front-end spellings of the store (8 casts and forms) and of the output loops and constants (about 20) change nothing.

**Learned**
- A split piece's priority counts the ranges its block references when the split is made (symptom
  2026-11-17-0013): desc's reload piece had 4 x 7 = 28 against the shifted count's 8 x 4 = 32; with the
  pos/at locals other ranges' pieces raise it to 9 ranges, 36. A diagnostic volatile store through desc in the block
  confirms such a case in one compile.

**Next**
- #2975's six parts need the RW source text or natural forms that give the same bytes.
