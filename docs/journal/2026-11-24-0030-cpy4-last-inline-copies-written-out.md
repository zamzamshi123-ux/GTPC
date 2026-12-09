# 2026-11-24: cpy4, the last inline copies the original lacks, written out (#3736, #3901, #1985, #2834, #4006)

**Job:** the copies left after cpy3 (journal 2026-11-23-2315-cpy3-*, PR #3999) that move LINK 7.0's .text under
`link7.py --emulate-order`. The maintainer's rule from 2026-11-23 applies: the bytes have to be right and the code
readable, and how the original's text looked doesn't matter. So a form nothing backs is fine when it removes a copy
the original lacks, as long as it carries a FAKEMATCH tag that says what it stands in for.

## Notes as I go

- *SetCamDirectlyBehind (52cd90).* cpy3's form: Process_FollowPed_SA's two calls written out as the inline's
  expansion, in a block with `CCamera *pCam = &TheCamera;` and the argument as a `bool` local, then the store and
  `if (!bCamBehind)` with the second store. Same bytes. Tagged under #3901.
- *GetAnimLoopStart/End (608f00, 61c0f0).* Both minigun tests call `GetAnimLoopEnd(false)`/`GetAnimLoopStart(false)`,
  and the 2D magnitude is written out with the y term first: `CMaths::Sqrt(v.y * v.y + v.x * v.x)`. Same bytes. These
  forms don't match: the x-first sqrt, `Magnitude()` through a float local or a block (10 bytes at +a3f in both),
  `m_vecMoveSpeed.Magnitude2D()` and the sqrt on m_vecMoveSpeed (14 bytes from +4e4), and a CVector2D constructor
  (10). New issue #4006.
- *DotProductUnbracketed (#1985).* The roll test written out as an inlined call's expansion: a block holding
  `const CVector &v1 = GetMatrix().GetRight(); const CVector &v2 = vecTempRight;` and the unbracketed sum stored to a
  `float fDot` declared before it, then `CMaths::Abs(fDot)`. Same bytes. These forms don't: without the references
  (13 bytes at +873); with one `const CVector &` reference and no block (4 at +a35); with the reference and a temporary
  but no block (8 at +83); with only v1 in the block (8 at +83); with `GetMatrix().xx` and the other members (13). The
  helper is gone.
- *H (#2834).* `float(... + 1.0f) * 0.5f`, a functional cast, is the same bytes in all four water corners. The
  C-style `(float)(...)`, a unary plus, a comma expression and `0.5f * (...)` are 733 bytes off from +a8. A block
  with the argument as a float local (with or without a result local) is 750, the same as without H. `-(-(...))` is
  947. The helper is gone. The tag stays under #2834, and so does the function-scope MaxDeltaX/MaxDeltaY.
- *ScaleAllForced (460630, #2781).* lnk6's best written-out form (`while`, a local index, the scale as a local, one
  reference) stays 1 byte off at +89e. That's case 18's second `if (GetSlot(...))`, where the original tests
  `[edx + eax]` and ours tests `[eax + edx]`; its Extract's test is `[eax + edx]` in both. These don't fix it: the
  probe with 1 to 6 locals and 30 to 38 terms (1 to 28 bytes), or 3 to 8 locals and 40 to 72 terms (15 or 16); `i` or the scale declared at
  function scope (first, after VehicleRef, after pPacket); each call as a macro-style `do { ... } while (0)` or a block
  holding its own index and scale; the first loop walking a `float *` row pointer (683 bytes from +3e, and 2182 with
  `for`), or through a row pointer or `CMatrix &` local. In case 18, a probe at the top or before the second if
  (1 term: still the 1 byte, more: 7 to 15), `!= NULL`, an index local, or a functional cast of the index, the
  test or the pointer (6 bytes at +509) don't change it either. The helper stays.
- *rwD3D9RasterGetTopRaster (4cd360, #2892).* The source site written out (`srcTopRaster = raster; while (...)`, or
  in a block) is the same bytes. The target site isn't. Walking the global's copy directly or in a block (`while`,
  `for`, `goto`, a rotated `if`/`do`, either test order) is 578 bytes off from +c. Most of that is one padding byte:
  the source walk takes edx and adds a `mov edx, ecx`, and the target walk reads its first parent through ebp after
  the copy, where the original reads it through ebx before. A `parent` local (in any declaration or test order, or
  as a `for`) gets to 101 bytes. VC6 keeps the helper's body in the object under `static`, `static __inline`,
  `__inline` and `static __forceinline` alike, so no keyword drops the copy. The helper stays.

## Done

- Camera.cpp: Process_FollowPed_SA's two SetCamDirectlyBehind calls written out (FAKEMATCH #3901).
- PlayerPed.cpp: the minigun's GetAnimLoopStart/End calls, and the 2D magnitude written out y first (FAKEMATCH
  #4006).
- Automobile.cpp: the roll test's dot product written out, and DotProductUnbracketed is gone (FAKEMATCH #1985).
- Shadows.cpp: U's functional cast, and H is gone (FAKEMATCH #2834).

## Measured

`link7.py --emulate-order --compare` and lnk6's drifts.py. Main is origin/main c3b3a4b03, before #3999. The
branch is measured twice: once on c3b3a4b03, and once rebased onto 25e39f934, which has #3999:

| | main c3b3a4b03 | branch on c3b3a4b03 | branch on 25e39f934 |
|-|-|-|-|
| drift rows | 16 | 10 | 7 |
| first .text drift | 460630 | 460630 | 460630 |
| COMDATs LINK takes from another object | 2 | 0 | 0 |

Gone: 52cd90 (SetCamDirectlyBehind), 608f00/608f40 and 61c0f0 (GetAnimLoopStart/End), 6b5750
(DotProductUnbracketed) and 70cdd0 (H). #3999 took 474540 and 57c330, and 7bb77c (x3d_quat.obj's alignment row) went
with them. After both PRs, the copies left are 460630 and 4cd360. The other rows (the 46a610 pair and the three LIBCMT
rows) aren't copies.

## Left

- 460630 ScaleAllForced (#2781): 1 byte at +89e for every written-out form tried.
- 4cd360 rwD3D9RasterGetTopRaster (#2892): 101 bytes at best with the target site written out.

## Learned

- To write an inline's call out with its bytes, copy the expansion's shape: the parameters as locals (references
  for reference parameters) in a block of their own, and the result stored to a variable outside the block.
  SetCamDirectlyBehind and DotProduct both match this way.
- When a by-value inline's only job was to keep a bracket node away, a C++ functional cast `float(x)` can do the same,
  where a C-style cast doesn't (H).
- VC6 writes out a static C helper's body even when every call to it is inlined, whatever inline keyword it has.
