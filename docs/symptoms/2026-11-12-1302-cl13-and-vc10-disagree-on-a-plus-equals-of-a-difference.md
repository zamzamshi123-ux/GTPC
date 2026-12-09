# cl 13 and VC10 disagree on `z += c - m`

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: float

**Symptom:** in `CRoadBlocks::CreateRoadBlockBetween2Points` (4619c0) the cars' height is adjusted in an if/else:
`OurMat.GetTranslate().z += 0.3f - BoundBoxMin.x;` and the same with `.z`. Steam's 466360 (certain) has
`fld min; fsubr 0.3; fadd z`, which VC10 gives from that source. The compact exe has `fld z; fsub min; fadd 0.3f`, the
branches merged after the `fsub`, and cl 13 gives `fld 0.3f; fsub min; fadd z` from it.

Measured on cl 13 alone with the branches as if/else on a bool (a test file):

| source | cl 13 |
|---|---|
| `z += 0.3f - m` | `fld c; fsub m; fadd z` |
| `z = z + (0.3f - m)` | `fld c; fsub m; fadd z` |
| `z = z + 0.3f - m` | `fld z; fadd c`, then `fsub m` in each branch |
| `z = z - m + 0.3f` | `fld z; fsub m; fadd c`: the compact exe's |
| `z -= m - 0.3f` | `fld m; fsub c; fsubr z` |
| `z += 0.3f - (s ? m1 : m2)` | `fld m` in each branch, `fld c; fsub st, st(1); fadd z` |

`z = z - m + 0.3f` takes VC10 from Steam's bytes (48 bytes off to 97), so no form found gives both. Either Steam's
source differs from 1.0's here, or a form neither table has gives both. Android's form was kept.
