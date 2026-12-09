# Two data placements that each fit a count window can overflow it together, so measure them combined

Family: tools

**Symptom:** two data-placement PRs each add declarations to headers that the same count-fragile unit reads, each
one's gates pass on its own base, and the merge of both differs in that unit. datA (#3640) added carctrl.h +2 and
gamelogic.h members; datB (#3642) added `CCheat::m_nLastScriptBypasstime` to cheat.h (+1 in carctrl.cpp,
Init_overlay.cpp and Stats.cpp). After both, `CStats::ConstructStatLine` (55a780, Stats.cpp) differed by 3 bytes.

**Try:** merge the other open data PR into yours (or main once it has landed) and measure the fragile units on the
combination, then pay what's left in the PR that lands second. datB measured top-of-file shifts on the merge: Stats'
function matches at -8, -7, -5, -3, -2 and +1 to +3 and differs at -6, -4, -1, 0 and +4, a fragmented window, and
carctrl.cpp's 430050 and Init_overlay.cpp's 5bd830 match from -3 to +3. One more symbol in cheat.h pays it, libGTASA's
DWARF-only `CCheat::GenerateCheatHashKeys()` (cheat.h:324, which no libGTASA unit defines and PC lacks), declared as
#3499's payments are:

```cpp
    // libGTASA's DWARF declares this (cheat.h:324), as Android's header does; no libGTASA unit defines it, nor does PC:
    // a payment (#3499) for Stats.cpp's count window (55a780), after the members cheat.h, carctrl.h and gamelogic.h
    // gained (#2746)
    static void GenerateCheatHashKeys();
```

Data PRs in flight at the same time touch the same headers more often than code PRs do, so treat each one's window
result as valid only for its own base, as
[11-20-2153](2026-11-20-2153-camera-cpps-count-window-follows-its-own-bss-placement-so-a-free-header-fit-can-vanish-within-the-hour.md)
found for Camera.cpp.
