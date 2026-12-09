# A DWARF name paired by use can hold the negation of PC's variable

Family: locals

**Symptom:** a bool local of ours was renamed to libGTASA's DWARF name because it sits where ours does and is used in
the same test, and the bytes stayed the same. But the name now says the opposite of what the variable holds.
`CWeather::Update` (72b850, weather.cpp): lnm2 (#3577) renamed `bPlayerClimbing` to libGTASA's `bPlayerInAir`.

**Try:** check the flag's sense in libGTASA's rows and location list before taking its name. aud6 (#3590) read them:
libGTASA's `bPlayerInAir` (856) is set to 1 when there's no task (858:2, `cbz r0` to `movs r1, #1`) or when the task
is NOT `TASK_SIMPLE_CLIMB` (858:82, `cmp r0, #0xfe; movne r1, #1`), and line 862 tests, for the FindPlayerPed call on 863,
`!(m_FrameCounter & 7) && !bPlayerInAir`. Android's text agrees. PC's code holds the other value: `xor bl, bl`, then
`mov bl, 1` only for CLIMB. cl won't invert a bool's starting value for you: libGTASA's sense written out
(`= true; ... = false;` with `!bPlayerInAir` in the test) and Android's `== NULL || != CLIMB` expression both give other
bytes. Neither of those two is libGTASA's own form, though: under r15c the first gives the location list =1 then =0,
where libGTASA's is =0 then =1, and Android's puts the first FindPlayerPed on the declaration line (856), where
libGTASA has it on 857; no splice tried so far gives libGTASA's list with its rows (aud7). So the DWARF's variable is
the same slot and the same test, negated, and its name can't be PC's:

```cpp
// FAKEMATCH (#3489): libGTASA's DWARF local here is bPlayerInAir (856), which holds the NEGATION of this one ...
// real name unknown: named from its use (was bPlayerInAir, the name of libGTASA's negated local)
bool bPlayerClimbing = false;
if (FindPlayerPed()->GetPedIntelligence()->GetTaskActiveSimplest() &&
    FindPlayerPed()->GetPedIntelligence()->GetTaskActiveSimplest()->GetTaskType() ==
        CTaskTypes::TASK_SIMPLE_CLIMB)
    bPlayerClimbing = true;
```

A pairing by position and use is only as good as the values agree. For a flag, compare which value it starts at and
which branch sets it; a name that states the opposite of the value is a contradiction even with the same bytes.
