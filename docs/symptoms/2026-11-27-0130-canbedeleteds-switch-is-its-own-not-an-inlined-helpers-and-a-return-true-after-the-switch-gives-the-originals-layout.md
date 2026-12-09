# CanBeDeleted's switch is its own, not an inlined helper's, and a `return true;` after the switch gives the original's layout

Family: flow

**Symptom:** decompiling.md's flow row from 2026-11-07 (docs/decompiling.md:4647) says that `CPed::CanBeDeleted`
(5df100, #23) gets the original's switch layout (`dec eax; jne <true>`, falling into the shared `xor al, al`) only by
calling `CanBeDeletedEvenInVehicle()` and letting cl inline it, because Android's switch written out gives `je <false>`
"with or without a `default`". Ped.cpp was written that way until #4219. But that call makes CanBeDeleted wait on
the later CanBeDeletedEvenInVehicle (5df150)
([11-26-1812](2026-11-26-1812-inlining-an-own-function-defined-later-in-the-file-makes-the-caller-wait-as-calling-it-does.md)),
and the original emits CanBeDeleted in the first pass, ahead of it. doc59's census counted it as "waiting on its own
later function".

**Try:** write the switch out with no `default`, and `return true;` after it. hlb (#4219, 2026-11-27, merged 01:34Z; audit
aud95 pending), main's Ped.cpp:2521-2530:

```cpp
switch (CharCreatedBy)
{
case RANDOM_CHAR:
    return true;
case MISSION_CHAR:
    return false;
case REPLAY_CHAR:
    return false;
}
return true;
```

try-func: 0 failed, and Ped.cpp goes 1 to 0 out of place. Android's `default: return true;` is 5 failed, and
`case MISSION_CHAR: case REPLAY_CHAR: return false;` then `return true;` is 1 failed. libGTASA backs the switch being
CanBeDeleted's own: its rows are at libGTASA's Ped.cpp:6130-6148, not CanBeDeletedEvenInVehicle's :6153.

So the 2026-11-07 row is out of date in two ways: the written-out switch can give the original's layout (with the
`return true;` after it, which the row didn't try), and the inlined call isn't the original's text. Under the
2026-11-24 ruling an inline's expansion written out is plain code. The row should be read with this file until the next
fold.
