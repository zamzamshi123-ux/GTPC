# LLVM merges an early-out arm's loop step with the end-of-body step, so the rows can't place PC's second step

Family: flow

**Symptom:** PC's bytes have a loop that steps on two paths, one copy in an early-out arm and one at the end of the
body, and cl never copies a block that doesn't end the function, so the source had two steps. libGTASA's rows and
inlined records show only one, and a splice of the two-step form shows only one too, but on another line. LLVM merges
the two copies into one block. Which copy's line and inline record survive depends on LLVM, not on anything in the
text: libGTASA kept the arm's, and r15c on our text keeps the second's.

**Try:** write the arm that the columns and blocks back, keep the second step PC's bytes need, and say in the comment
that the rows can't place it. lds10 (#3769) did this in `CVisibilityPlugins::RenderWeaponPedsForPC` (732f30). The
arm's test is at 566 (`||` at :13, `m_pWeaponClump` at :23). Its `GetPrevious` inline is at 568, inside the loop body's
block. SetupLighting (572:9) and ResetGunFlashAlpha (622:9) are at the body's depth. So the body starts with an
early-out (VisibilityPlugins.cpp:233-237), and the splice gives libGTASA's 508 bytes:

```cpp
        if (!pPed || !pPed->m_pWeaponClump)
        {
            pLink = pLink->GetPrevious();
            continue;
        }
```

The step at the end of the body (VisibilityPlugins.cpp:285) stays. The splice keeps that copy's line, as it did for
the old if/else form, so don't read the single row as evidence that the step at the end isn't there.
