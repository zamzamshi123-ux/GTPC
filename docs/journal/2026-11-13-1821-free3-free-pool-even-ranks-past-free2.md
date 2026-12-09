# 2026-11-13: free3, the free pool's even ranks past free2: one match, four drafts closer, six read

Task: the even-ranked drafts of `nearmiss/free-pool.txt` that free2 (#2305) didn't reach, ranks 26-46, all unclaimed in
the previous six hours when taken. Each was read against the original with a sequence diff (helpers/s24/sd.py, and a
copy that masks stack offsets and registers, build/f3/sdm.py in the worktree).

**Matched**
- `CCollision::ProcessSphereTriangle` (416ba0, #17): every edge and corner case sets fFinalDistance before it copies
  vecFinalPoint (the original's calls come ahead of the copies), case 3 included, and Android's `CVector vec = vec3 -
  vec1;`. The last two instructions were a scheduling place one `#615` node short, which was Vector.h's bracket round
  operator/='s reciprocal, kept by #1830 for TestSphereTriangle's draft; that draft is 782 bytes either way and no
  matched function needed it, so it's gone. Symptom 1821-a-call-ahead-of-a-copy-*.

**Closer, still drafts**
- `CTaskComplexProstituteSolicit::ControlSubTask` (6669d0, #259), 142 -> 123: member selects (`fld` in each arm),
  fRand * fForceVal at the push, `(iRand & 0xffff) < 255`.
- `_rpD3D9SkinVertexShaderMatrixUpdate` (7c78a0, #341, VC6), 218 -> 78: matrixArray read in the else ahead of the
  local-space test, nodeInfo read ahead of the inverse-world call, `temmatrix.flags = 0;`, `&shaderConstantPtr[i * 3]`.
  Symptom 1821-vc6-a-biased-*.
- `CPedGeometryAnalyser::ComputeEntityBoundingBoxCornersUncached` (5f1fa0, #238), 2487 -> 2265 bytes: the FLT_MAX
  bounds are a chained assignment (immediates stored z, y, x). The rest is the twelve Min/Max updates, which the
  original stores on both paths; an if/return Min gives the original's code (411 bytes left) but breaks matched
  functions as Maths.h's body, so the original used something else here.
- `CVehicle::FlyingControl` (6d85f0, #22), 124 -> 85 masked instructions: the wind tilt forces are
  `(-fForceOffset) * attack * step * turnMass * GetUp()` with operator*(float, CVector) (40fe90).

**Read, unchanged in code** (notes added to their comments): `CCarAI::UpdateCarAI` (41da30: the GetPosition() pairing
is the hash of two `$T` numbers per square; T1's dummy probe flips sites independently, no count fixes all),
`CAnimManager::LoadAnimFile` (4d47f0: an S2 scratch turn in the ANP3 block), `CGrassRenderer::DrawTriPlants` (5dad00:
three induction pointers and a count-up index in the original), `GetControllerSettingTextKeyBoard` (52fe10: Android's
loop and switch forms), `_RwImageResample` (80c600: the hoisted nArea copied twice per pixel),
`CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0: pAnim coloured before `this`).

**Learned**
- A header bracket kept "for a draft" is worth re-testing: the draft may no longer need it while another does better
  without it (here a single `#615` node decided a match).
- `try-func --diff` shows the original's column only as far as ours goes, so a sequence diff of a SHORTER draft
  under-counts the original; compare lengths (`bytes against`) before trusting the count.

**Next:** 5f1fa0's Min/Max form (what inline stores on both paths and still lets every other CMaths::Min caller match);
7c78a0's store order and nodeInfo's register; 6669d0's y difference stored ahead of the x select and the 3000 constant's
register.
