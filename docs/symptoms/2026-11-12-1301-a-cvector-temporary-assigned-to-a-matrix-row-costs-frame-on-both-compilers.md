# A CVector temporary assigned to a matrix row costs frame on both compilers

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: locals

**Symptom:** `CRoadBlocks::CreateRoadBlockBetween2Points` (4619c0) had a frame 0x18 bytes larger than the compact exe's
with cl 13 (0x124 against 0x10c) and 4 bytes larger than Steam's 466360 with VC10 (0x10c against 0x108), every stack
offset moving with it. Its barrier loop set the matrix as Android does:

```cpp
OurMat.GetForward() = CVector(DiffUnit.y, -DiffUnit.x, 0.0f);
OurMat.GetRight().x = DiffUnit.x; /* ... */
OurMat.GetUp() = CVector(0.0f, 0.0f, 1.0f);
```

VC10 also hoisted the temporaries' constant members out of the loop into stack slots and copied them through integer
registers, where Steam stores each member with `fst`/`fstp` in the loop, sharing one `fldz`.

**Try:** write the rows member by member, as the same function's car placement already does:

```cpp
OurMat.xy = DiffUnit.y; OurMat.yy = -DiffUnit.x; OurMat.zy = 0.0f;
OurMat.xx = DiffUnit.x; OurMat.yx = DiffUnit.y; OurMat.zx = DiffUnit.z;
OurMat.xz = 0.0f; OurMat.yz = 0.0f; OurMat.zz = 1.0f;
```

Both frames then match their originals (0x10c with cl 13, 0x108 with VC10), and VC10 went from 991 bytes off to 48. As
two compilers agree on it, it's the original's form, and Android's temporaries are the rewrite.
