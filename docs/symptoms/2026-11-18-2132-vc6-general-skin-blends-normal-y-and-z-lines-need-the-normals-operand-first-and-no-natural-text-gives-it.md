# VC6: the general skin blend's normal y and z lines need the normal's operand first, and no natural text tried gives it

Family: floats

**Symptom:** `_rpD3D9SkinGenericMatrixBlend` (7c9da0, FAKEMATCH #2762) is 224 bytes off with its sums bare. Every
integer instruction is the object's. The one-bone normal x line is already the object's when bare. The y line has the
object's term order (z, y, x) but every product's operands are turned round. The object loads `in->z` and `in->y` first
and `m->_21` first. The z line is off in both term and operand order: the object has y, x, z, with the normal's operand
first in all three. VC6's commute log for the bare form shows why. `in->x` is the bare `[_originalNormals+0]` (`1.4007`).
`in->y` and `in->z` are `[tv882]` and `[tv886]` (`1.8007`), made after the matrix's temporaries in the same statement.
The matrix's y and z row reads are `tv839/843/848` and `tv859/863/868` (mod 4: 3, 3, 0), so `_22`, `_23`, `_32` and `_33`
outrank the normal (`1.c007`), and `_21` and `_31` rank under `in->x`. The y line needs `_22` and `_23` moved to 0 or 1
and `_21` above 0. The z line needs `_32` and `_33` moved the same way and `_31` left at 0, or tied with the normal's
operand written first. The issue's bracket search found no form that does both.

**Try:** these, each with `try-func.py --diff` (bytes off, from the object's), so they aren't repeated. "Tagged points" means the
FAKEMATCH's point macros kept as they are, so only the normals vary:

| form | off |
|---|---|
| all six lines bare (the issue's figure) | 224 |
| bare, with `(_m)->m[r][c]` (D3DMATRIX's array) for `_rc` | 224 (the same code) |
| bare points, normals with each product written `(_in)->c * (_m)->_rc` | 224 (the same code) |
| bare points, normals as the SDK's `RwV3dDotProduct((const RwV3d *)&(_m)->_r1, _in)`, or with its arguments the other way round | 224 (other bytes) |
| all six lines as `RwV3dDotProduct(row, _in)` (points `+ (_m)->_r4`), either argument order | 450 (from +50) |
| tagged points, normals bare | 170 (from +c0) |
| tagged points, normals as `RwV3dDotProduct`, all 8 per-line argument orders | 130 (from +c0, all 8 the same) |
| Android's indexed inputs (`&originalVertices[i]`, `&originalNormals[i]`, no `++`) | 1116 (integer code moves) |

`RwV3dDotProduct` is the closest of these. Its brackets round each operand make both operands paren trees. The ranks of
those trees follow the pointers' symbol numbers (`matrix` 13 against `originalNormals` 2), so the matrix's read comes
first in every product, whichever argument is written first. Neither order is the object's for the y and z lines. The
volatile reads in the tagged x and z normal macros take the normal's operand out of the address-temporary ranks. No
natural text found here does that. A per-operand local or copy would change the frame. **Unconfirmed**: an SDK macro
that brackets only the normal's operand might rank it first, but no such SDK text was found.
