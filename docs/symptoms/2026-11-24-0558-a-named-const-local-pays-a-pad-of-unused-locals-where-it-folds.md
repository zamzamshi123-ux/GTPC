# A named const local pays a pad of unused locals, where it folds

Family: locals

**Symptom:** a function matches only with N unused `int nUnused = 0;` locals (the count moving a temporary's number
across a rank wrap or a pool), and nothing in Android's text or the DWARF pays for them.

**Try:** N named `const` locals for literals the function uses, declared where the pad was: each is one symbol, as an
unused int is, and cl folds its value into the uses. Same bytes for StartShake_Train 53fa70 (1), KillPedWithCar (1),
ApplyCollision (3), PickNextNodeRandomly 42de80 (5), ProcessCommands1200To1299 48b590 (8) and CBike::ProcessControl
6b9250 (8), with the pads' windows (a `const float cPadN = 1.0f;` sweep gives the int pad's). Use one only where it
folds as the literal does: in a comparison, a store, a call argument, `MAX`, an integer add or a `(x & 3) + n` it's
the same, but in a float product with a non-constant, a negated comparison (`> -c`), a `CMaths::Pow` argument or a
product of two of them (`c * c`; one `cSqr = 16.0f * 16.0f` is fine) cl 13 orders the x87 operands otherwise (6b9250:
6 bytes at +2ca7). It doesn't stand in for incremented pads (Heli's five `nUnused++`: 1 to 14 consts differ).
