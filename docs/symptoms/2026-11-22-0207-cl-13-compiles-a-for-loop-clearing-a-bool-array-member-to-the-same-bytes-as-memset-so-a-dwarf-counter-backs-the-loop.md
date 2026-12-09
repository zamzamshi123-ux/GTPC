# cl 13 compiles a for loop clearing a bool array member to the same bytes as memset, so a DWARF counter backs the loop

Family: loops

**Symptom:** ours clears a member array with `memset`, Android's text clears it with a loop, and PC's bytes are what
memset gives. libGTASA's DWARF has the loop's counter as a function-scope local whose only location is a constant.
`CControllerConfigManager::UpdateJoyButtonState` (52f510) clears `m_arrJoyButtonState`, a
`bool[MAX_NO_POSSIBLE_BUTTON_RESPONSES]` of 17 (controllerconfig.h:171, 224). The DWARF has `Button` at function scope
(4319, a constant 0 and no other location), and the second loop's `ButtonNo` in a block of its own.

**Try:** write Android's loop. cl 13 turns it into the same code as the memset, so the DWARF's counter decides the
form. spl3 (#3768) landed it with the same bytes (ControllerConfig.cpp:2542-2551). A whole-file try-func kept
ControllerConfig's count-fragile 52fe10:

```cpp
void CControllerConfigManager::UpdateJoyButtonState(int PadID)
{
    int Button;

    for (Button = 0; Button < MAX_NO_POSSIBLE_BUTTON_RESPONSES; Button++)
        m_arrJoyButtonState[Button] = false;
```

The counter is declared on its own line at the top, not in the `for`, because the DWARF puts it at function scope.
A for-init counter would get a block of its own
([11-20-2154](2026-11-20-2154-a-for-init-counter-gets-its-own-block-even-when-the-loop-is-the-whole-body-and-the-dwarf-dump-finds-the-loops-line-diff-cant-map.md)).
