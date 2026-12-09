# A local missing from the DWARF in PC-only code is no evidence

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: tools

**Symptom:** a FAKEMATCH tag says a local "isn't in the DWARF", but the code round it has no counterpart in libGTASA:
mobile compiled that block out. `CMenuManager::DrawContollerScreenExtraText` (57d8d0): the PC-only button-combo text
block has no rows in libGTASA (nothing between 990 and the closing 1003), and the DWARF keeps only a function-level
`ErrText` at 992 with no location, the variable that block uses. Locals declared inside a block the preprocessor
removed never reach the DWARF, so their absence says nothing.

**Try:** before taking "not in the DWARF" as evidence against a local, check that libGTASA has rows for the code
around it. A function-level local with no location, followed by a run of lines with no rows, marks a compiled-out
block. Then let the binary decide. Here the original reads the combo colour from its stack slot after CRGBA's
constructor (`mov eax, [esp+14h]`), while the same function's two `SetColor(CRGBA(...))` temporaries read it through
the constructor's returned eax. That's a named object (decompiling.md: cl uses the constructor's return value for a
temporary and the slot for a named local), so `CRGBA ComboColour(...)`, with the DWARF's `ErrText` for the text,
matches with no tag (#2387).
