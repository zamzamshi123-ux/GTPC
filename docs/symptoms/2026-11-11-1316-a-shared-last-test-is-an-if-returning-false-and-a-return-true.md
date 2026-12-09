# A last test the original shares with an earlier path is an `if` and a `return true`, not a returned compare

Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.

Family: flow

**Symptom:** a `bool` function whose last test is a float compare, and the original's code for it is one block that two
paths reach: the earlier path's `||` chain falls into it and the later path jumps back up to it. Ours ends with its own
copy of the compare, `fcomp` / `fnstsw` / `test ah, 0x41` / `jp`, and keeps the earlier one too. Seen in
`CVehicle::CanPedStepOutCar` (6d1f30, #22), 0x122 bytes against 0x100, where the upright path ends
`... || m_vecTurnSpeed.MagnitudeSqr() > 0.02f * 0.02f) return false; return true;` and the draft ended
`return m_vecTurnSpeed.MagnitudeSqr() <= 0.02f * 0.02f;`.

**Try:** write the last test the way the earlier path writes it, as an `if` returning `false` and a `return true;`:

```cpp
    if (m_vecTurnSpeed.MagnitudeSqr() > 0.02f * 0.02f)
        return false;
    return true;
```

That matched, the two copies merging into the first. `return ... ? true : false;` and `if (x <= c) return true;
return false;` were each 52 bytes off: the compare has to be the same way round as the earlier path's for the copies to
come out the same and merge.

Found by a sweep: each non-literal `return x;` of every `bool` draft (12 of them) written as `if (!x) return false;
return true;` and as `if (x) return true; return false;`, one at a time. Only this one matched.

# Two early returns for an `||` test

In the same family of sweeps, `CPlantMgr::SetPlantFriendlyFlagInAtomicMI` (5db650, #228) matched with
`if (!pColData || (numTris = pColData->m_nNoOfTriangles) == 0) return false;` as two tests, each with its own
`return false;`, with the count read into its local between them. The draft's comment had the original testing both
before pushing `ebp`, `esi` and `edi`, which ours pushed first. Splitting each top-level `if (a || b)` with a body ending
in a return into two `if`s (26 drafts) matched nothing else.
