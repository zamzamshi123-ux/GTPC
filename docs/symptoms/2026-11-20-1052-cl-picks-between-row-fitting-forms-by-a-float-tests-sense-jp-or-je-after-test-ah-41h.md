# cl picks between row-fitting forms by a float test's sense: `jp` or `je` after `test ah, 41h`

Family: floats

**Symptom:** two forms of an `if` fit libGTASA's rows equally well: an early return on `x > k` with the rest in an
`else`, or the rest in the then-arm under the opposite test `x <= k`. One of them is a byte off under cl, with `jp`
where the original has `je` after `fnstsw ax; test ah, 41h`.

**Try:** take the sense that gives PC's branch. Both forms fit the rows, so they can't decide, but cl's x87 compare
branches differently for `x > k` and `x <= k`. `CGroupEventHandler::ComputeFleePedResponse`
(5fa130, epi4 #3576): libGTASA has the loop at depth 2, in a block. Both of these put it there, and only the first
gives cl's bytes:

```cpp
if (membership.GetLeader() == NULL ||
    (pThreatPed->GetPosition() - membership.GetLeader()->GetPosition()).MagnitudeSqr() > 64.0f)
{
    return NULL;
}
else
{
    int i;
    for (i = 0; i < CPedGroupMembership::MAX_NUM_MEMBERS; i++)
```

`if (membership.GetLeader() && (...).MagnitudeSqr() <= 64.0f) { int i; for ... }` is 1 byte off (`jp` for `je`).
