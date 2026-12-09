# 2026-11-14: what CMaths::Min and Max are (solo31)

**Done:** read every Min/Max form that Android and its DWARF have, and measured each body form against every matched
function and draft (`try-func.py --all`, 2 minutes a run). Android's Maths.h is ours. It has `CMaths::Min`/`Max(float,
float)` as ternaries and the `MIN`/`MAX` macros, and nothing else for the game: the DWARF's other two, `Max<unsigned
int>` and `Min<int>`, are templates in RWMBR's DXTTextureSwizzler.cpp, an Android-only driver. The DWARF has 302
inlined copies of CMaths::Min and 322 of Max, with float parameters and no local. Our src has about 210 CMaths::Max, 200
CMaths::Min, 580 MAX and 600 MIN calls. 41 of them use the other spelling from Android's text (CMaths where Android has
the macro, or the reverse). About 90 MAX and 95 MIN calls have their operands the other way round from Android's,
almost all with the constant first.

**Learned:**
- The line table's columns say the original's body is `if (v1 < v2) return v1; else return v2;`, defined after the class
  at Maths.h:213 and 221 (docs/symptoms/2026-11-14-0741-cmaths-min-*). That body explains the #2396 shape. The return
  temporary keeps the result on the x87 stack to one store after the join, where the ternary makes a conditional store,
  or a store in each arm with `mov [x], imm`. With Android's text it matches PopCycle's and the occluder's #2396 functions,
  the Timer draft, GenerateHeli but for `t`, and ProcessEntityCollision with Android's DotProduct order, and it brings 5f1fa0
  from 2265 bytes to 411.
- It also makes five matched functions differ: 423000, 429a70, 6b1880, 6e6ef0 and 6f86a0, on operand and x87 order from
  the temporary's numbers. CastShadowEntityXY's draft gets worse (229 to 2547). Those functions' current forms are
  probably tuned to the ternary's numbering, like ProcessEntityCollision's swapped DotProduct.
- The `if` and `else` each add a front-end symbol (docs/symptoms/2026-11-14-0741-an-if-*), which flips
  PlayLoadedDialogue (no pad) or LoadAndPlaySpeech, depending on the form, besides the Camera, Stats and PedGroup pads.
- solo11's `MIN(300, x)` against `MIN(x, 300)`: the macro is a ternary and keeps the source's comparison. Under the if
  body the Timer draft matches with `MIN(300, x)` unchanged.
- Local forms (`float r = ...; return r;`) also fix GenerateHeli, PopCycle and the occluder. But they break 32 matched
  functions (most of solo20's 237 are cascades of those in the same files), and the DWARF has no local. Assigning to a
  parameter (`if (v1 > v2) v2 = v1; return v2;`) breaks 85.

**Decided:** Maths.h stays as it is. No set of forms keeps everything matching, so this follows the brief's rule. The
if/else body is the original's by the DWARF, but five matched functions without pads, a sixth on the front-end count
and the CastShadowEntityXY draft would have to be reworked first. No src change here.

**Next:** switch Maths.h to the out-of-class if/else bodies together with: Android's `MIN` in `CEntity::PreRender` and
`UpdateAreaDodgyness`, Android's DotProduct order in ProcessEntityCollision, the #2396 locals dropped in PopCycle,
occlusion and GenerateHeli's `z`, and the five functions above re-matched under the new numbering. That set of edits is the change that was measured
(also in #2396's comment).
