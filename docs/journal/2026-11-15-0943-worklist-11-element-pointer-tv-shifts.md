# 2026-11-15: worklist 11, items 4, 6, 8 and the held-back 7086b0/4caea0 (wl11)

**Done**
- 4b7cd0 `CInformGroupEventQueue::Add` MATCHES (was 50 masked). The worklist's "absolute pointer against an offset" was
  a relocation addend (both walk `ms_informGroupEvents + 8`), so an element-pointer local changes nothing (identical
  code). What it needed: libGTASA's nesting (the rest under `if (iFreeSlot != -1)`, `return false` after it), which
  gives the loop its own `return false` copy, and an outer `else iTime = 0;` on the IsMember test, which the original
  executes (`xor ebx, ebx` on that path) and which reorders the colouring (iTime 17 -> 21, slot 19 -> 17).
- 5f5a30 `CPedGeometryAnalyser::GetIsLineOfSightClear` MATCHES with Android's text for fDot (no bracket round the
  DotProduct call): its normals' x/z temporaries go to 3 mod 4 and y's to 1, which gives the original's x, y, z sums.
- 557530 CRope::Update and 4165b0 CCollision::TestSphereTriangle: not #2579's rule, as their commute lines have no
  `[tvN+0]` operand (split members and front-end `$T`s only). Notes in both.
- 723750 CBulletTraces::AddTrace: by #2513's pools, none of the six dot products' operands is a tv (camera rows are
  globals class, the differences' `$T` members locals class), so tvhook has nothing to count. ch22's requirement, now
  16-24 more pools ahead of the camera rows' overflow pool, stands. Note added.
- 7086b0 CShadows::CastShadowEntityXY: tvhook and a rank model (symptom 0942) show no uniform shift works; every
  whole-RHS bracket (76) leaves it at 19 masked or worse. Note added.
- 4caea0 D3D9RasterClearGeneric: topRaster ($29) needs 3 more locals-class symbols first used ahead of it; per-branch
  x, y give +2 with identical code. Note added. 4cc970 not worked.

**Learned**
- A store the source repeats on a path where the value is already there can be what moves the colour priorities
  (symptom 0942).
- A full-file logging compile of Shadows.cpp is only ~12 s, and a cut file can compile a function differently: cutting
  Shadows.cpp after 7086b0 drops later callee bodies (StartStoring, StopStoring, AffectColourWithLighting), and the cut
  object's list x orders differed from the real one (they were the original's at 708f23). Cut only when no
  callee is defined below.
- `tools/rank-drafts.py <addr>` re-compiles the working tree's source (about 12 s for Shadows.cpp), so it can score
  variants directly; helper `rv.py` in the worktree's build/wl11 does that.

**Next**
- 7086b0: find what makes an extra strength-reduced temporary between a loop's list y and list x pointers.
- 4caea0: three natural locals first used before the 8-bit branch's topRaster.
