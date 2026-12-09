# 2026-11-14: zcmp, the zero-compare rule on seven RW and two game drafts

**Done**
- Applied #2535's zero-compare rule (a compare with 0 uses the zero register only when it tests a variable) to the
  seven RenderWare drafts its scan listed (80e270, 7c9680, 761170, 81f360, 7f5b10, 754e20, 759790), diffing each against
  its SDK object with the VC6 kit (`ida/vc6r/kit`: tv.py, scan.sh).
- `_rxD3D9VertexShaderDefaultLightingCallBack` (761170): the spot loop's counter is tested and then incremented after
  the if, and one uninitialised `radius` serves both light loops; 210 -> 197 instructions off the SDK object (98 -> 85
  masked). Still a draft (0x5aa bytes against 0x5b0).
- Notes, no code change: 7f5b10 (a goto into the else arm gives the SDK's shared discard tail but not its registers),
  80e270, 7c9680, 759790 (allocation: the tested operands are variables on both sides), 754e20 (the hunk is a loop
  bound, not a compare with 0), 81f360 (the hunk is in code only the SDK's revision has).
- Game: scanned `tools/rank-drafts.py --part Game --show 200` for hunks with `test r, r` on one side and `cmp r, r` on
  the other, and for a callee-saved `xor` on one side only. Hits: 4c8e60 (claimed by solo94), 614720 (matched on main),
  4dd4a0, 5d9900; the rest of the xor hits (4b7cd0, 426ef0, 4d47f0) are loop counters. Notes on 4dd4a0 and 5d9900.

**Learned**
- In every hunk looked at, the tested value was a variable on both sides: the hunk came from the zero's range (or a
  loop variable's register known to be 0), not from the admission (docs/symptoms/2026-11-14-2356-*).
- AllocEnvMapPipeAtomicData (5d96f0) also matches written single-exit, with both assignments reaching one `return
  pData`; its inlined copy in 5d9900 doesn't change either way.

**Next**
- 761170: the push order of the `_rwD3D9VSGet*InLocalSpace` calls needs the matrix computed first; an `ltm` local does
  that but moves the light lists in the frame. A form that does it without a new frame slot is the next lever.
- 7f5b10: vertexSize's priority (solo91's volatile probe) is still the gap.
