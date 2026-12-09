# A local set before an argument's last use gets a slot of its own, set after it the argument's home

Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.

Family: locals

**Symptom:** the original has a slot of its own for a local (a `push ecx` for it in the prologue), where yours keeps the
local in an argument's home once that argument is in a register. Seen in `CTrain::FindMaximumSpeedToStopAtStations`
(`6f5ba0`, #284): the original loads `pMaxSpeed` into `edi` and keeps `MinDistToStation` in the slot its first `push ecx`
makes, and the draft kept it in `pMaxSpeed`'s home.

The draft had

```cpp
    float MinDistToStation, DistToStation;

    *pMaxSpeed = 50.0f;
    MinDistToStation = 10000.0f;
```

**Try:** set the local ahead of the argument's use. `MinDistToStation = 10000.0f;` before `*pMaxSpeed = 50.0f;`, and
`float MinDistToStation = 10000.0f;` as the declaration (either place in the list) with the store after it, all
matched. In the original the store through `pMaxSpeed` still comes first: only the order in the source decides whether
the two live ranges overlap, and so whether cl lets the local share the argument's slot.

**Unconfirmed:** the other way round, a local the original keeps in a dead argument's slot may want its first assignment
after the argument's last use; that's untried.
