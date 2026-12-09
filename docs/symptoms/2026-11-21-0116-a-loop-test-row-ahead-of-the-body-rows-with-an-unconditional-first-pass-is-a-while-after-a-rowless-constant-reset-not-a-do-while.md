# A loop test row ahead of the body rows, with an unconditional first pass, is a `while` after a rowless constant reset, not a `do`-`while`

Family: loops

**Symptom:** libGTASA's code runs a loop's body once before any test, every time the loop is reached, which reads as
a `do`-`while`, but the header test's line is before the body's lines. `CBugstarPC::ReadConfigData` (509650,
BugstarPC.cpp), read four times, one line each: ours and Android's is
`int count = 0; do { c = fgetc(file); buff[count++] = c; } while (c != '\n');`, and libGTASA's test is on line 42,
ahead of the body on 44 and 45 (count is declared on 41).

**Try:** a `while` whose first test is known true: a constant store to the tested variable just before it, which
clang folds with no row of its own and rotates the loop so the body comes first. lds5 (#3637, `fm/lds5/rcd.py`)
spliced it under r15c: this gives libGTASA's code (212 of 212 bytes), rows and location lists, `count`'s const 0
included, which appears only with a separate `count++;`. The `do`-`while` doesn't give the rows, and the `while`
without the reset gives other code:

```cpp
        c = 0;
        int count = 0;
        while (c != '\n')
        {
            c = fgetc(file);
            buff[count] = c;
            count++;
        }
        buff[count] = '\0';
```

cl gives the same bytes as ours. Not landed: the reset's text and line aren't shown anywhere (it has no row), so it
waits for a ruling. A test row before the body rows is the header-tested loop's mark; what the first pass shows is
only that the first test was folded.
