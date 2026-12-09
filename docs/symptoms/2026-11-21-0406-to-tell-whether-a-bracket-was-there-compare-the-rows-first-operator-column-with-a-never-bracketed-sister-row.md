# To tell whether a bracket was there, compare the row's first operator column with a never-bracketed sister row

Family: floats

**Symptom:** a tag's bracket came off as a count lever (it matched without it), and the question is whether the
original had it: a column counted by hand from a guessed indent or spacing can't say if the row's tokens are one to
the right for a `(`.

**Try:** find a sister row that was never bracketed, with prefix text of the same length, and compare the first
operator's column (aud12, #3664, for lev's CastShadowEntityXY brackets, #2735). `ForwardTX`'s row (2595) against
`ForwardTY`'s (2596): the first `*` is at 34 in both, where a leading `(` would put TX's at 35. `SideTX` (2598)
against `SideTY` (2599): 28/28, and the later columns differ only by `GetRight` against `GetForward` (+2, +4), no
bracket's shift. For the sums with no sister row, the columns alone: 2607 has `=` at 14, `+` at 23 and `-` at 35,
exactly

```cpp
	Points[0].x = BaseTX + ForwardTX - SideTX;
```

at one tab's indent (a tab is one column), where a `(` would put the `+` at 24. So the four brackets were not there,
as lev's removal assumed. The sister row cancels the indentation and spacing out, which a lone column can't (compare
[11-20-1708](2026-11-20-1708-the-same-condition-columns-in-a-sister-function-mean-the-same-text-so-read-the-sisters-spelling.md)
for sister functions).
