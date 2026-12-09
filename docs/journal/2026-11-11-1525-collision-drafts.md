# 2026-11-11: Collision.cpp drafts (#17)

## Done

- Matched eight of the twelve drafts: `CalculateColPointInsideBox` (411ec0), `TestSphereBox` (4120c0),
  `TestLineTriangle` (413ac0), `ProcessLineTriangle` (4140f0), `ProcessVerticalLineTriangle` (4147e0), `RayPolyPOP`
  (415620), `TestLineSphere` (417470, FAKEMATCH #1692) and `SphereCastVsCaches` (4181b0). All but the last by
  parentheses (see the symptom file of the same time); `DecompressTranslationVector` in CompressedFloat.h now has them.
- `SphereCastVsCaches`: testing `pT->pEnt` before copying it to `pNewEntity` (Android copies, then tests) moves cl's
  loop pointer from `&pTest[i].boxId` to `&pTest[i].pEnt`, as the original has.
- `TestLineSphere` needed, besides parentheses, `fMagSqr = CMaths::Sqr(fMagnitude)` as a local (the frame's extra float),
  `!(a <= b)` for the early test (`test ah, 1; jne`) and `CMaths::Sqr(m_fRadius)`.
- `ProcessColModels` is down from 29 to 7 bytes with the drafts' bodies compiled.

## Learned

- Redundant parentheses are a strong, cheap lever on x87 scheduling and on which operand cl spills; a greedy search over
  the function's assignments is worth running on any float draft.

## Left

- `SphereCastVersusVsPoly` (415cf0, 29 bytes: V[0].z's `movsx` around the plane offset's `fmul`),
  `ProcessColModels` (4185c0, 7 bytes: base/index order in the disk loops, 0.35f loaded second, both following the
  function's expression numbering), `TestSphereTriangle` (4165b0, 835 bytes) and `ProcessSphereTriangle` (416ba0,
  1671 bytes, frame and tail-merging). Parentheses in `CColTrianglePlane::GetNormal` took ProcessSphereTriangle to 1145
  bytes but cost ProcessColModels and SphereCastVersusVsPoly, so they aren't in.
- 417f10 (`mov eax, ecx / ret`, no callers) stays in asm. 41b180 is CollisionPlugin.cpp's, already matched there.
