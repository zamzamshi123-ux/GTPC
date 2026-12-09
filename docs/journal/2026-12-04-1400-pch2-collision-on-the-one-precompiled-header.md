# 2026-12-04: Collision on the one precompiled header (#4885, pch2)

**Done:** Collision.cpp compiles with precompiled.h, and precompiled_collision.h (Draw.h, Timer.h, the maths headers and
`<new>`), its creator and its project entries go. One include line stands in for it: 2DEffect.h, read between ColLine.h
and ColModel.h only for its IL, tagged FAKEMATCH #4958 under the user's 2026-12-04 ruling ("anything tagged").

**Why there:** the original's run puts `CColLine()` (4119c0) between the precompiled `CMaths::Sqr` and
`operator/(const CVector &, float)`, then the precompiled CVector and CMatrix copies (411a00-411a80), then ColModel.h's
CCollisionData accessors (411af0 on). A copy of a precompiled inline comes out where the unit's own IL passes its `.pch`
offset (docs/symptoms/2026-11-25-1428-*):
- `CColLine()`'s record (0x3ce7) is already between `CVector()` (`.pch` 0x33f1, which it inlines) and `operator/`
  (0x41e1), so nothing has to change ahead of ColLine.h;
- ColModel.h's records start at 0x44d6, ahead of `operator/=` (0x4710), `CMatrix()` (0x48be) and `CMatrix::operator*=`
  (0x53cf), so they need about 0xf00 more IL after ColLine.h.

pch1's single pads went on the unit's first line, which moves `CColLine()` as well: that's why Collision improved only
from 4 to 2 with them. Measured at the new line, the smallest headers that give 0 out of order are AEStreamThread.h,
2DEffect.h, AESmoothFadeThread.h and AnimBlendAssociation.h; 2DEffect.h has no static data or dynamic initialisers.

**Gates** (on origin/main 12ecf0baf): in the PR.
