# An inline getter written with an if and two returns, not a ?:, turns a float sum round

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: floats

**Symptom:** in `a.y + b.y`, with `a` a reference returned by an inline whose body picks one of two members and `b` a
member read through a call's result, the original loads `b` first (`fld [ebx + 10h]; fadd [edx + 4]`) and yours loads
`a` (`fld [edx + 4]; fadd [ebx + 10h]`). Writing the terms the other way round, bracketing them, or moving the
constant changes nothing, as cl orders the operands of the sum itself. `CWeapon::FireInstantHitFromCar` (73ec40, #39)
was 4 bytes off that way, in `GetFrontSeatPosn().y + GetColModel().GetBoundBoxMax().y + 0.2f`, after several passes.

**Cause:** the inline's form. `CVehicleModelInfo::GetFrontSeatPosn` was Android's
`return m_vehicleType == 5 ? m_pStructure->m_positions[0] : m_pStructure->m_positions[4];`. Written as

```cpp
const CVector &GetFrontSeatPosn()
{
    if (m_vehicleType == 5)
        return m_pStructure->m_positions[0];
    return m_pStructure->m_positions[4];
}
```

the sum loads the box first and the function matches. The branch is the same code either way (`cmp; jne; lea`).

Measured in a scratch file with cl 13.00.9466 at `/O2 /Gy /GX /MT`, with `V(... , m->Seat().y + e->GetColModel().Max().y
+ 0.2f, ...)`:

| `Seat()`'s body | x87 |
|---|---|
| `return type == 5 ? s->p[0] : s->p[4];` | `fld [esi+4]; fadd [eax+16]` (seat first), either order in the source |
| `if (type == 5) return s->p[0]; return s->p[4];` | `fld [eax+16]; fadd [esi+4]` (box first) |
| `return s->p[type == 5 ? 0 : 4];` | seat first |
| the box's getter returning a `V` by value | box first, but from a stack copy |

The change flipped one function elsewhere: `CStats::ConstructStatLine` (55a780), the Stats.cpp pad (#1259), which
depends on symbol numbers mod 64. With `/DNONMATCHING` it still matches, so it's the pad's count and not the code.

**Try:** where the operands of a float sum come out the other way round whatever their order in the source, and one
of them comes from an inline that picks between two values with `?:`, write that inline with an `if` and two returns.
