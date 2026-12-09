# cl 13's preprocessor replaces a macro parameter named `f` inside a float literal's suffix

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: tools

**Symptom:** a function-like macro copied from Android fails to compile with `C2059: syntax error : 'bad suffix on
number'` (and `missing ')'`) at every use. Android's `#define SECTOR_FROM_COORD(f) CMaths::Floor((f) / 50.0f + 60.0f)`
did this in Entity.cpp: cl 13.00.9466's preprocessor takes the `f` of `50.0f` and `60.0f` for the parameter and
substitutes the argument there too, where a standard preprocessor keeps `50.0f` as one pp-number.

**Try:** give the parameter another name (`x`); the expansion is otherwise the same and every user still matched
(SECTOR_FROM_COORD in World.h). The original, built with this compiler, can't have had a parameter `f` next to an `f`
suffix either, so the name of a macro parameter is no evidence either way.
