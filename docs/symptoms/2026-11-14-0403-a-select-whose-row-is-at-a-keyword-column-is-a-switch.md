# A select whose compare row sits at a statement keyword's column is a switch, which cl 13 doesn't if-convert

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: flow

**Symptom:** a function ends in two constant returns chosen by a flag. The original tests the flag and branches to a
separate epilogue for each constant, and cl computes the result without a branch (`sete; lea eax, [eax*8 - 1]` or
similar) whichever way the `if`, `?:`, early returns, `goto` or a result local is written.

**Try:** read Android's row for the select (`tools/lines.py --cols` in ../gtasa-android). r15c gives an if-converted
`if`, `if/else`, early return, result local or `goto` the condition's column (an `if` at depth d puts it at d+5), and a
`?:` the condition's own column. Only a `switch` (or a loop header) puts the load and compare at the keyword's column. So
a row at a bare statement column is a `switch` on the flag. cl 13 lowers `switch (flag) { case true: return -1; default:
return 7; }` as `dec al; je` and keeps both epilogues. `case false:` (or `case 0:`) lowers to `test al, al` and is
if-converted like the `if`. `CPopulation::ChooseCivilianOccupation` (612f90): 34 bytes and 11 masked instructions to 3
bytes and 2. What's left there is the original's `test al, al; jne` where `case true` gives `dec al; je`.
