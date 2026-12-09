# A dead store's value that both compilers drop is invented, even where the rows back the store

Family: locals

**Symptom:** libGTASA's rows or a location list show that a store was there, but the next statement overwrites it.
clang and cl both drop it, so any value gives the same rows and the same bytes. A value gets picked from nearby code
and lands with a plain note. `CTaskSimplePlayerOnFoot::PlayerControlFighter` (687530) shows the case. libGTASA calls
GetSprint in an `if(` (1210:13) and has the select at the next `if`'s condition (1212:7). An r15c splice gives those
rows, and `nBreakOutCommand`'s six-range location list, only with a store in the first `if` (sel3, #3755; the select
table is in
[11-21-1958](2026-11-21-1958-a-selects-row-and-column-give-the-source-shape-ternary-if-else-braced-or-not-init-then-if-or-switch.md)).
sel3 took `MCOMMAND_END_SPRINTAWAY` from the lock-on block's sprint test.

**Try:** land the store with its row evidence, and tag the value. aud19 (#3761) checked it. sel3's splices with
`MCOMMAND_END_RUNAWAY` and with `MCOMMAND_END_QUICK` give the same rows and location list. PC trials with RUNAWAY, with
`MCOMMAND_IDLE` and with a bare `pPad->GetSprint();` all give 0 failed. The value is backed by nothing, and "every
invented part stays tagged" (#3418's ruling), so it went under a new issue (TaskPlayer.cpp:1199-1202 (at cb4eec8ec)):

```cpp
            // FAKEMATCH (#3759): the stored value is in neither binary (both compilers drop the dead store, and any value
            // gives the same rows and bytes); SPRINTAWAY is invented, from the lock-on block's sprint test
            if (pPad->GetSprint())
                nBreakOutCommand = MCOMMAND_END_SPRINTAWAY;
```

The `// real name unknown: ...` marker (#3299) covers names only. It doesn't stand in for a tag on a value, a
constant or a form.
