# Two arms that inline the same callee are ordered by the inlined records' call lines

Family: flow

**Symptom:** an `if`/`else` whose two sides both end in the same inlined call (a list's `GetNext`), the rows for the
tests fit either arm order, and ours had the one-call (paused) arm first.

**Try:** read the `DW_TAG_inlined_subroutine` records of that callee: each keeps its own `DW_AT_call_line`, and the
earlier line is the arm written first. In `FxEmitterBP_c::Update` (4a2bc0, fxEmitter.cpp) the paused arm's `GetNext`
(0x366dbe) has call line 460 and the `UpdateParticle`-false arm's (0x366dd0) 455, with the `UpdateParticle` test
(441) two lines after the paused test (439), so the paused arm comes last. An r15c splice of ours swapped the two
`GetNext` location lists against libGTASA's; the flipped form gave none. aud8 (#3609) landed it, same bytes:

```cpp
        if (prtPtr->m_fxSysPtr->m_playStatus != FX_PAUSED)
        {
            if (UpdateParticle(deltaTime, prtPtr))
            {
                ...
            }
            else
            {
                prtPtr = (FxEmitterPrt_c *)m_particleList.GetNext(prtPtr);
            }
        }
        else
        {
            prtPtr = (FxEmitterPrt_c *)m_particleList.GetNext(prtPtr);
        }
```

The depth rows alone hadn't settled it. Other uses of an inlined call's line are in
[11-20-0710](2026-11-20-0710-an-inlined-calls-call-line-places-an-assignment-and-locals-on-one-declaration-line-are-one-declaration.md)
and [11-20-1529](2026-11-20-1529-r15c-puts-an-inlined-calls-call-line-where-the-call-starts-and-a-merged-ldrd-on-the-second-arguments-line.md).
