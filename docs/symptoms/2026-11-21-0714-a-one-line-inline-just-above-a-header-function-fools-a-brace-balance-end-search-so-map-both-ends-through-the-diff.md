# A one-line inline just above a header function fools a brace-balance end search, so map both ends through the diff

Family: tools

**Symptom:** a dump pass over header inlines, relocated to a newer tree, reports a function's locals as LOCAL-MISSING,
or compares almost nothing of it. Its range is one line long.

**Try:** map the range's end through `git diff -U0` as well as its start, and don't trust a brace count from the start
line. rsw3 (#3680) relocated dmp's `jobs.json` with `dkit/mkjobs3.py`: header starts mapped through the diff from
dmp's base, ends by brace balance from the start line:

```python
def brace_end(L, i):
    d = 0; seen = False
    for j in range(i, len(L)):
        d += L[j].count('{') - L[j].count('}'); seen = seen or '{' in L[j]
        if seen and d <= 0: return j
```

When the start line is a one-line inline, the count opens and closes on it, and the range ends there. 54 header
ranges came out different from dmp's ends. `dkit/fixhdr.py` re-mapped both of dmp's ends through the same diff
mapping, and all 10,040 jobs then relocated.

What the 54 were (aud15, re-running mkjobs3's header step on 4820e358d from dmp's jobs on its base 50150e53f):
- Only two start on a one-line inline. TaskCar.h's `void SetMoveState(const int iMoveState) { ... }` is the start
  line of CTaskComplexEnterCarAsDriverTimed::Clone (663..663 instead of 663..668) and of
  CTaskComplexEnterCarAsPassengerTimed::Clone (694..694 instead of 694..700).
- In 51 more, dmp's own start line on its base isn't the function's line either. It's a member or a declaration near
  it, e.g. CTaskComplexWander::GetTaskType at TaskGoTo.h:477, `uint8 m_bAllNodesBlocked : 1;`. Brace balance then runs
  on to some other block, and mapping both ends gives back dmp's range, which doesn't cover the function.
- Task.h's `IsSimpleTask` one-liner above `CTaskComplex::MakeAbortable` isn't one of them: MakeAbortable's range is
  56..59 in both job files.

Checking every start line (tid1, on a208d6593) finds 56 header jobs whose first line doesn't name the function: the 54
plus two whose ends happened to agree, CTaskComplexCarDriveMissionFleeScene::GetTaskType (starting on the one-line
destructor above it) and CTaskComplexWanderMedic::Clone (starting on a `};`). Re-found in the tree by the in-class
finder rsw3's header sweeps use (`kit/hdr.py`'s `inclass_definitions`), all 56 have their real ranges. The header
line-diff and DWARF sweeps find their own ranges that way, so only dmp's dump passes read the stale ones. Re-dumped
and re-run over the 56 (`dkit/dump.py`, then `scope2.py`, `v4r/names.py` and `v4r/dcl.py`), they give no items. The
stale ranges had given two, both false: LOCAL-MISSING `p` in CTaskComplexAvoidOtherPedWhileWandering::Clone and
CTaskComplexFollowNodeRoute::Clone, whose stale ranges (members above the class's Clone) never reach the body that
declares `p` (dmp's names.txt has the same two).

So mapping both ends keeps a stale range stale. Before comparing a relocated header range, check that its first line
names the function, and re-find the function by its text where it doesn't. The diff mapping is the one `kit/remap.py` uses for
the rewrite tables
([11-20-2202](2026-11-20-2202-after-a-wave-of-merges-a-re-sweep-mostly-finds-what-earlier-fixes-left-behind-and-rsws-delta-missed-csweeps-dead-stores.md)).
