# 2026-11-13: triage of the next 40 drafts by deciding stage (tri2)

**Done:** rescanned all 177 game drafts (none matches outright on main) and took the 40 closest after #2153's table,
skipping drafts named in an issue comment in the six hours before. I classified each one's first difference by the
compiler stage that decides it, from the logging compiler's lines, and added the result to
`nearmiss/triage.txt` and to the top of each draft's comment. Rough counts: 10 colour or slots, 7 scheduler (4 of them
ties or regions), 6 block layout, 4 loop optimiser, 3 x87, 2 operand order, the rest source or crack. Two matched from
the table: `CCollision::SphereCastVersusVsPoly` (415cf0) and `CGlass::CarWindscreenShatters` (71c2b0), both capped
scheduler regions whose break needed 4 and 3 more pseudo-instructions (FAKEMATCH #2213, #2214). The node count was
measured first, as #2139 says, and it was exact both times. `CCustomRoadsignMgr::CreateRoadsignAtomicA` (6feda0) went
from 22 bytes to 16 with a statement Android dropped (`z *= scale.z`).

**Learned:** constant stores that tie in the scheduler come out in block order, so a run grouped differently from the
original can be a missing statement (symptom 1223-tied-stores...). A float that's only copied leaves no `#615`, named or
bracketed, so a capped region of copies can't be moved that way (symptom 1223-a-float-that-is-only-copied...).
For SphereCast, the four nodes could also come from brackets in `CColTrianglePlane::GetNormal` plus `GetNormalOffset`,
but GetNormal's count breaks the matched `ProcessColModels` (4185c0) by 8 bytes, so the brackets stay in the function.
`_rwD3D9NativeTextureGetSize` (4cd360) is a frame-alignment case. The aligned ebp frame takes ebp from the allocator,
so its two counters spill. The frame log gives every variable align=4, so whatever asks for the 8-byte alignment
isn't one of the frame's variables.

**Decided:** I left Almamu's ch16 drafts (5d8590 and the three osw.cpp ones) unannotated. ch16 claimed and released
them while this pass ran, so they have rows in the table only. Each match uses brackets that only set a count, tagged
FAKEMATCH, because no natural form gave the count.

**Next:** the rows with H confidence and a direction: 6750a0 (`this` needs 8 more allocator priority than
&m_pCurrInteriorInfo's temporary), 6feda0's remaining commute (trans's numbers against the vertex values). Then the
statement-by-statement reads that missed-techniques.md suggests for 73b550, 56f8d0, 695090 and 4e6550.
