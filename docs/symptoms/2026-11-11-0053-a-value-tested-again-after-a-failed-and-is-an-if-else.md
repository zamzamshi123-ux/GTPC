# A value tested again after a failed `&&` is an `if`/`else`, not one condition

Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.

Family: flow

**Symptom:** the original tests the same value twice on one path: a chain of `&&` tests whose failures all jump to a block
that tests the first value again, placed after the code the chain falls through to. Android's single condition tests it
once, and cl lays the blocks out in another order (here 450 bytes off in a function of 1488).

Seen in `CEventHandler::ComputePlayerCollisionWithPedResponse` (`4b8ce0`, #36): the original goes
`m_pPed's DefendMult > K? no -> L`, `the other's > K? no -> L`, `m_pPed's > the other's? yes -> fall`, then the bump
response, then `L: m_pPed's > K? no -> bump`, then the fall. Android's

```cpp
if (eOtherPedMoveState != PEDMOVE_WALK && mine > K && (theirs <= K || mine > theirs))
    bFall = true;
```

came out with one test of `mine > K`, and so did nested `if`s setting `bFall = true` in each arm (those merged the two
compares' tails instead).

**Try:** an `if`/`else` whose arms each assign the result of a comparison:

```cpp
if (eOtherPedMoveState != PEDMOVE_WALK)
{
    if (mine > K && theirs > K)
        bFall = mine > theirs;
    else
        bFall = mine > K;
}
```

matched, and so did the same as a ternary inside the condition. The repeated test is what gives it away: the `else`
arm has to test the value the failed `&&` already tested.
