# Line-table columns give a local's name length, and the DWARF its name

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: tools

**Symptom:** tools/line-diff.py pairs a condition of ours with the original's line, with the same number of columns but
other gaps between them, so a statement is written in the original's form but with an operand of another length. In
`CTaskComplexKillCriminal::CreateFirstSubTask` (68dc60), libGTASA's line 1609 has columns [10 23 56]: `||` 13 characters
after the condition starts and the `m_pCriminal` load 46 after.

**Try:** solve the gaps for the name. For `!NAME || NAME->GetCriminal() != m_pCriminal` the `||` is at length + 2 and the
load at 2 x length + 24, so both give an 11-character name; `NAME == NULL || ...` fits neither. llvm-dwarfdump on
libGTASA.so (`--name=<mangled> -c`) lists the function's locals with their lines: the one declared on 1606 is
`pDriverTask`, 11 characters (Android's text calls it pPartnersTask), and the event on 1612 is `eventHate`. With them
the line's columns are the original's exactly ([25 38 71], offset -15).
