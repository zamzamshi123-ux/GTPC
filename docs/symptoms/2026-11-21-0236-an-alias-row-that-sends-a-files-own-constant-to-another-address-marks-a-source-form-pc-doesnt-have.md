# An alias row that sends a file's own constant to another address marks a source form PC doesn't have

Family: data

**Symptom:** a file's own `.rdata` run (still an asm placeholder) won't come out whole: one of its values is a constant
nothing reads, and config/aliases has a row that sends that constant's symbol somewhere else, to a pooled `__real@` or
to another file's label. TaskCollisionResponse.cpp's 86f10c-86f168 had
`?ms_fMinVertDamageImpulse@CTaskComplexHitPedWithCar@@2MB,unk_858b3c`: HitHurtsPed's vertical test reads the 3.0f at
858b3c, `__real@40400000`, while the original's member sits at 86f12c and nothing reads it.

**Try:** take the row as the sign that PC's text doesn't read the constant there, and write what PC reads (datD, #3651,
[journal](../journal/2026-11-21-0130-datD-rdata-foreign-table.md)). The test became the number, the row became
`__real@40400000,unk_858b3c`, and the section came out the original's whole:

```cpp
// PC's tests the minimum first, as an if-else chain with a return in each arm. Its vertical test reads the pooled
// __real@40400000, not ms_fMinVertDamageImpulse (86f12c, which nothing reads): PC's text has the number (or a macro of
// it) where Android names the member
    else if (pPed->m_vecDamageNormal.z < -0.8f && m_fImpulseMagnitude > 3.0f)
```

The same pass found it the other way round twice: Bmx.cpp's `BMX_BILLS_EXTENSION_LIMIT` was an invented constant
aliased to 8714bc, which is Automobile.h's `BILLS_EXTENSION_LIMIT` in the include order (the row now sends that one
there and the invented one went), and TaskGoTo.cpp's invented `fTargetRadiusCopy` (c18db4) was
`CTaskComplexGoToPointAnyMeans::ms_fTargetRadius`, set by its own initialiser from `CTaskSimpleGoTo::ms_fTargetRadius`.
So before placing a `.rdata` run, list the file's aliases whose name is one of the file's constants or an invented one:
each points at a reader that has the wrong source form or a definition with the wrong name.
