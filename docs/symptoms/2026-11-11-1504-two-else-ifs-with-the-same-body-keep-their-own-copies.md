# Two else-ifs with the same body keep their own copies of it; one merged condition shares them differently

Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.

Family: branches

**Symptom:** a long `if`/`else if` chain where several branches set the same flag (`bSkipTestEntirely = true;`), and
the original has three copies of that store, each loading the reference into another register (eax, ecx, edx), where
ours has fewer and lays out the end differently (41 instructions). Seen in `CObject::SpecialEntityPreCollisionStuff`
(59fee0, #59), whose draft had two of Android's branches merged:

```cpp
else if (m_pAttachToEntity == pPhysical || pPhysical->m_pAttachToEntity == this ||
         (m_pAttachToEntity && m_pAttachToEntity == pPhysical->m_pAttachToEntity) ||
         (m_nPhysicalFlags.bPoolBallPhysics && !m_nPhysicalFlags.bDoGravity &&
          !pPhysical->m_nPhysicalFlags.bPoolBallPhysics))
    bSkipTestEntirely = true;
```

**Try:** Android's two branches, each with its own body:

```cpp
else if (m_pAttachToEntity == pPhysical || pPhysical->m_pAttachToEntity == this ||
         (m_pAttachToEntity && m_pAttachToEntity == pPhysical->m_pAttachToEntity))
    bSkipTestEntirely = true;
else if (m_nPhysicalFlags.bPoolBallPhysics && !m_nPhysicalFlags.bDoGravity &&
         !pPhysical->m_nPhysicalFlags.bPoolBallPhysics)
    bSkipTestEntirely = true;
```

matched. cl merges the two blocks itself, so the asm doesn't show two branches, but how they were written still
decides which copies it keeps. Android's other differences from the draft (`bDoingShift == true`, the 342 test as a
nested `if`) made it further off, alone or together with this one. Compare `2026-11-11-0403`, where two `if`s with
the same body and a `return` were one `||` in the original.
