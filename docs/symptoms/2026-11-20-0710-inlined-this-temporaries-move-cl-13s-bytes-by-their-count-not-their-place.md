# Inlined `this` temporaries move cl 13's bytes by their count, not by where they are

Family: locals

**Symptom:** a count-sensitive function has inline getters (`GetState()`) at some sites and plain member reads
(`State`) at others, libGTASA's DWARF shows the inlined records at other sites than ours, and putting them where the
DWARF has them changes the bytes.

**Try:** count the inlined calls, not their places. In `CGarage::Update` (44aa50, #3473, bal #3554) libGTASA has
`GetState()` inlined only on the respray switch (885); the deactivated test (858) loads `State` plainly. With the DWARF's
forms at 858, 867, 885 and 1112, two inlined calls fewer than ours, cl was 48 bytes off from +1096, and three fewer 12
bytes off from +1839. Moving the rotary door's `GetState()` to the other of its two tests kept the bytes. The function's
later commuted pairs rank by their temporaries' C2 numbers mod 4
([11-14-1045](2026-11-14-1045-locals-cant-separate-two-inline-temporary-pairs.md)), so each inlined `this` temporary
removed shifts them, and where one sits doesn't matter. The DWARF's unused `int32 what;` moved no C2 number either (an
untouched local is 0 in C2's numbering:
[11-20-0044](2026-11-20-0044-what-a-pads-unused-local-costs-and-which-zero-code-constructs-cost-the-same.md)).

So a DWARF form that removes an inlined call from a count-sensitive function needs another `this` temporary to make up
the count, and the DWARF backs none there. CGarage::Update's two contradicted sites were tagged rather than changed:

```cpp
// FAKEMATCH (#3473): libGTASA's DWARF has no inlined GetState() on this line either (858: a plain State load at
// column 40); its only GetState is the respray switch's (885), which reads State here. What cl's bytes follow is
// the count of these inlined `this` temporaries, not where they are: ...
if (Flags.bDeActivated && GetState() == GSTATE_CLOSED)
    return;
```
