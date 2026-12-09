# A counter of the for loop reused after it is the DWARF's one i

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: locals

**Symptom:** a function needs a second counter name (`j`, `i2`) where Android's text has two variables called `i`
(`for (int i = ...) {...}` and later `int i = pool.GetSize();`), and Android's two `i`s give other registers.
`CCheat::MayhemCheat` (439b20): 115 bytes off in Android's form.

**Try:** read the DWARF's locals (`tools/locals.py` in ../gtasa-android). MayhemCheat's lists one `i`, in the `if`'s
block, with no block of its own for the `for`: the original declares it in the `for` and assigns it again after the loop
(`i = pool.GetSize(); while (i--)`), which this cl accepts because its `for` scope leaves `i` in the enclosing block.
That matches, with no second name. Where the DWARF lists two `i`s, each in a block of its own (`CTrailer::ProcessEntityCollision`,
6cffd0), two `for (int i = ...)` loops match as they are: cl 13 accepts the second declaration too.
