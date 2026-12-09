# A zero stored from another variable's register follows which zero is defined first

Family: locals

**Symptom:** byte locals zeroed together, some kept in registers and one in memory, whose memory store takes its zero
from another local's register: ours `xor dl, dl; xor al, al; xor cl, cl` and Green2's store from `dl` (Red2's), the
original `xor cl, cl; xor dl, dl; xor al, al` and the store from `cl` (Blue2's). `CAutomobile::PreRender` (6aab50), the
siren colours.

**Try:** the order of the zeroes' definitions. `Red1 = 0; ... Green2 = 0; Blue2 = 0;` in declaration order copies
Green2's zero from Red2; `Red1 = Green1 = Blue1 = Red2 = Green2 = Blue2 = 0;` (Blue2 assigned first) or the six
statements from Blue2 back to Red1 copy it from Blue2 and match. The chain written from Blue2 (`Blue2 = Green2 = ... =
Red1 = 0`), and initialisers at the declarations, don't.

**Read (2026-11-17):** what the bytes show is a chain's semantics: `a = b = 0` stores right to left, each from the
value on its right, so Green2's zero taken from Blue2's register is `Green2 = Blue2 = 0`. The one chain is the form, no
longer tagged (#2782). Measured again: two chains colour 2 first (`Red2 = Green2 = Blue2 = 0; Red1 = ... = 0;`) match too,
colour 1 first is 9 bytes off (+83c), `Red1 = Red2 = 0;` per channel 10, the six statements from Red2 to Blue1 and the
chain from Blue1 to Red2 7 each (+83a); Android's six colours set in every case is far larger.
