# A jump table whose entry for 0 is default's block is `case 0:` with an empty statement of its own

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: flow

**Symptom:** the original has `cmp eax, 3 / ja default / jmp [eax*4 + table]` with four entries, and entry 0 is the
same address as the `ja`'s: no case 0 code of its own. Android's source has cases 1, 2 and 3 and a `default`.
`CCam::Process_M16_1stPerson` (5105c0), the attach direction's switch. With Android's four labels cl makes an if chain
(`dec eax / je` three times) and inlines differently; with a `case 0:` that repeats default's body it keeps both
copies, as the inliner weighs them differently (case 0's four `GetMatrix` calls stay calls, default's first is
inlined), and the function is 0x28 bytes longer.

**Try:** `case 0:;` (or `case 0: { }`) directly ahead of `default:`. `case 0:` and `default:` with nothing between
them are one label to cl, which drops the case (three left, the if chain again). An empty statement between them
keeps case 0 as a fourth target, so the switch gets its table, and the empty block then falls into default's: entry 0
is default's address, and default's block is weighed as one that case 0 falls into, which is what inlines its first
three `GetMatrix` calls and leaves the fourth (the logged weights 48, 72, 72, 119 against inlT 74). One change took
the function from 142 differing instructions to 46. What the original had there isn't known: a statement compiled
out of the release build fits.
