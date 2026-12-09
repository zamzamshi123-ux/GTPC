# An add, a compare and a select all at one column are a MIN macro, not a ternary

Family: flow

**Symptom:** our text has a ternary (`x = (a < b) ? a : b;`) or a two-step clamp. cl gives the same bytes for that as
for `MIN`, so the PC binary can't tell them apart. In libGTASA, every instruction of the expression has the same row
and column: the arithmetic inside the arguments, the `vcmpe` and the select. A ternary or a written-out clamp spreads
them over the tokens, with the add at its operator.

**Try:** write the macro, with its arguments in the order that puts the select at that column. sel2 (#3747) found
the expression at one column in all three of fx's wheel functions: `Fx_c::AddWheelSpray` (49fb30, libGTASA's 856:13),
`AddWheelSand` (4a0610, 1139:12) and `AddWheelDust` (4a09c0, 1260:12). There the ternary puts the add at the `*`
(:45). Only `MIN(1.0f, x)` gave libGTASA's code in the splice. `MIN(x, 1.0f)` and `CMaths::Min` gave other clang
bytes. All three landed with the same cl bytes (fx.cpp:441, 675, 766):

```cpp
                ratio = MIN(1.0f, pVeh->m_vecMoveSpeed.Magnitude() * 2.0f);
```

sel3 (#3755) found `CAudioEngine::ServiceLoadingTune` (5078a0) the same: the add, the min and the select are all at
158:13. The ternary puts the add at :47, and our two-step form gave other clang bytes. It landed as
`fVolume = MIN(fCurrentEffectsFaderScalingFactor + 0.005f, fVolume);` (AudioEngine.cpp:95).

This is the converse of
[11-21-0403](2026-11-21-0403-splice-a-written-out-form-before-reading-a-one-column-offset-as-a-macro-as-a-bracket-or-alignment-spaces-shift-the-columns.md).
Columns spread over the tokens are a written-out form, even when a hand count comes out one column short of them.
Every instruction at one column is a macro. A macro names each argument as often as its body does, so expand it
before you count the function's inlined-helper records
([11-21-1958](2026-11-21-1958-expand-min-and-max-before-counting-a-functions-inlined-helper-records-as-a-macro-names-each-argument-twice.md)).

**A select sunk out of its block keeps a row only as a one-column macro (lds10, #3769).** When LLVM sinks a select
out of the block it was built in, past a loop for example, r15c drops its line to 0 unless every token of it shares
one location, which only a macro expansion gives. So a sunk select that still has a real row in libGTASA was a
one-column macro, even where nothing else says so. `CGangWars::CreateAttackWave` (444810) has the group's gang choice,
compare and select included, at 898:10, the start of the right-hand side, and the select is sunk past the `Try`
loop. Ten written-out forms all left it on line 0: Android's if/else, a ternary with or without brackets, `!Group`,
init plus if, and a two-line `if (!Group) ... else ...`. Only a macro kept 898:10, and its splice gave libGTASA's 3276
bytes. A statement macro puts the select at :3. The compare is Android's `Group == 0`, as `Group ? Gang2 : Gang1`
gives other code in libGTASA. It landed with the same cl bytes and an invented name with the #3299 marker
(gangwars.cpp:780-786, 890; renamed in #3773):

```cpp
#define GANG_FOR_GROUP(group) ((group) == 0 ? Gang1 : Gang2)
...
        Gang = GANG_FOR_GROUP(Group);
```

**A MAX ternary the same way, with its argument order from r15c's bytes (lds24, #4051).** `CWanted::ReportCrimeNow`
(562120) loads `m_nWantedLevelBeforeParole`, compares and selects all at Wanted.cpp:948:19, the start of the right-hand
side, and stores at :17. Our ternary put the load at :36. Spliced word for word, `MAX(m_nWantedLevel,
m_nWantedLevelBeforeParole)` gave libGTASA's rows and r15c's bytes. `MAX(b, a)` and the three swapped ternaries
(`b > a ? b : a`, `b < a ? a : b`, `a < b ? b : a`) each changed r15c's bytes. It landed with the same cl bytes as
`m_nWantedLevel = MAX(m_nWantedLevel, m_nWantedLevelBeforeParole);` (Wanted.cpp:486), using Maths.h's `MAX`, which
Wanted.cpp already used, so no symbol was added. Where every row of a two-operand macro sits on one column, r15c's
bytes can still pick its argument order.
