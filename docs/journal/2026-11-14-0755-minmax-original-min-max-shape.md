# 2026-11-14: minmax, the original's CMaths::Min/Max shape, measured (#2426)

## Done

- Followed gcols' lead (#2420): libGTASA's rows for inlined Min/Max are Maths.h:215:9 then 216:3 and 223:9 then 224:3
  everywhere (no third line in 600+ rows). r15c candidates at those line numbers show that only
  `if (v1 < v2)` / `return v1;` / `return v2;` (with or without `else`) gives those rows: the compare's operator sits
  at column 9 and the select takes `return v1`'s column. Ternaries, however they're split, stay on one line.
- Put that body in Maths.h and ran try-func --all with and without /DNONMATCHING, plus mrank, for three variants:
  if/else, if/return, and Min only. The results are in the symptom file 2026-11-14-0755.
- It doesn't go in. Two matched functions are fixed with Android's text (610560 and 535fa0 use Android's `MIN`, where
  ours had CMaths::Min). Six others aren't fixed by anything natural: two Max sites schedule the join differently (423000,
  6e6ef0), and four are operand-order or count ties (429a70, 6ace70, 6b1880, 6f86a0). The Stats pad moves too.
- Opened FAKEMATCH #2426 for the header and tagged Maths.h. Noted the result in the 5618d0 draft, which matches with
  the original's Min, and in the 5f1fa0 draft (186 to 41 masked, and its "some other inline" guess was wrong).

## Learned

- `else` or no `else` is the same code for the drafts but a different symbol count: 4e6f60 and 51a740 match only
  without it, and 4e4840 only with it. So a header inline's statement shape moves count-fragile functions even when it
  declares nothing.
- A function that matches with CMaths::Min where Android has MIN or MAX is relying on the ternary. Two of the eight
  breaks were exactly that.

## Next

- #2426: write Min/Max the original's way, use Android's MIN in 610560 and 535fa0, and re-tune the others. Each one
  is a probe search like #1900's or #2343's (masked diffs; helpers in `/home/owner/.cache/gtasa-pc/helpers/minmax/`).
  Do it with Min and Max together: the original has both.
