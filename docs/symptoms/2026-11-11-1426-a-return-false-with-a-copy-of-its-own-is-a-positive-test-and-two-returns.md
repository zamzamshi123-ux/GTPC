# A `return 0` that keeps its own copy, beside merged ones, is a positive test and two returns

Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.

Family: flow

**Symptom:** several `return 0`s of a function merge into one block, but one of them keeps a copy of its own, and none of
the `else` or polarity forms of the other shared-return files moves the merge. Seen in
`CVehicleModelInfo::GetMaximumNumberOfPassengersFromNumberOfDoors` (4c89b0, #96): the boat test's `return 0` is kept
where it is and the trailer and 441/564 tests jump back to it, while the back seat test, last of three float compares,
ends in its own `xor eax, eax` at the end of the function, its compares jumping to the `return 1` when a coordinate
isn't zero. The draft had `if (x == 0.0f && y == 0.0f && z == 0.0f) return 0;` and all four went to one copy further
down (262 bytes off); the `else` round the rest (as in
[the else symptom](2026-11-11-1230-an-else-after-the-first-return-keeps-its-copy-of-the-shared-return.md)) changed
nothing on its own.

**Try:** turn the odd one's test round and give it both returns, then add the `else`:

```cpp
    if (pModelInfo->GetVehicleClass() == VEHICLE_TYPE_BOAT)
        return 0;
    else
    {
        ...
                CVector vecSeatPos = pModelInfo->GetBackSeatPosn();
                if (vecSeatPos.x != 0.0f || vecSeatPos.y != 0.0f || vecSeatPos.z != 0.0f)
                    return 1;
                return 0;
        ...
    }
```

With the seat test alone it was 150 bytes off; with the `else` too, 2 (an `||` of two model compares the other way round),
and then it matched.
