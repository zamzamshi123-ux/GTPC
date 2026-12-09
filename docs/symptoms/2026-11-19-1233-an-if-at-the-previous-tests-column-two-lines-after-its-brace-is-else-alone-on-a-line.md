# An `if` at the previous test's column two lines after its brace is `else` alone on a line

Family: tools

**Symptom:** libGTASA's row for a test sits at the same column as the test before it, two lines after that test's
closing `}`, so it reads as a separate `if`; but a separate `if` changes cl 13's code. `CAutomobile::PreRender`
(6aab50): the second test, `TimeVal > 412`, has its compare at column 9, the first test's, two lines after the
first's closing brace, and Android's separate `if` is 4828 bytes off from +812 (ld2).

**Try:** `else` on a line of its own with the `if` under it at the same depth (#3425). It gives the rows (the `else`
line has none) and cl's `else if` bytes:

```cpp
if (TimeVal < 100)
{
    ...
}
else
if (TimeVal > 412)
{
```
