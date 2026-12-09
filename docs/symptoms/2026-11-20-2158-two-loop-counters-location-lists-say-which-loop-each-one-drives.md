# Two loop counters' location lists say which loop each one drives

Family: locals

**Symptom:** libGTASA declares two counters on one line (`int32 i, j;`) for nested loops, and ours has them the natural
way round, `i` outer and `j` inner, with the names and the scope right and the bytes the same under cl.

**Try:** read the two location lists: they belong to the loops, not the names. In `CAnimBlendHierarchy::CalcTotalTime`
(4cf2f0) and `CalcTotalTimeCompressed` (4cf3e0), AnimBlendHierarchy.cpp 79/113, libGTASA's `j` has `=0 r10` and `i` no
location. That is the outer counter (zeroed once, kept in a register) as `j`, and the inner one, rebuilt from
`GetNumKeyFrames() - 1` on each pass, as `i`. An r15c splice with the roles swapped gives both lists exactly; rsw2
(#3624) landed it, same bytes (renaming loop counters was byte-neutral under cl):

```cpp
    int32 i, j;

    m_fTotalTime = 0.0f;

    for (j = 0; j < m_NumSequences; j++)
    {
        CAnimBlendSequence *pAnimSeq = &m_pSequences[j];
        ...
        for (i = pAnimSeq->GetNumKeyFrames() - 1; i >= 1; i--)
```

Android's text has `i` outer and `j` inner, each declared in its `for`.
