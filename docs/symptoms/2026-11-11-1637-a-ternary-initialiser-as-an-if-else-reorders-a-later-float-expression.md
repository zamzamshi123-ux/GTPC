# A ternary initialiser written as an if/else reorders a float expression further down

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** a function that's the original's code but for one x87 expression, where the original computes one factor
first and this the other (`fild; fmul [1/640]; fld st(1); fadd [MAP_OFFSET_X]` against `fld [MAP_OFFSET_X]; fadd st(1);
fild; fmul`), and no order or parenthesisation of the expression moves it. Seen in `CRadar::LimitToMap` (583350), in the
second of its four clamps.

**Seen:** the value the expressions use, `int16 limit_amount`, was a ternary (`!m_field78 ? 140 : (int16)NEW_MAP_SCALE`,
or Android's polarity). Written as an if/else,

```cpp
int16 limit_amount;
if (!FrontEndMenuManager.m_field78)
    limit_amount = 140;
else
    limit_amount = FrontEndMenuManager.NEW_MAP_SCALE;
```

the code up to the clamps is the same, and the second clamp comes out as the original's: it matched. `int16 limit = 140;
if (m_field78) limit = ...;` is 133 bytes off, and a `float` or `int32` local over 130. FAKEMATCH #1730, as Android has
the ternary.

**Try:** where a float expression's order won't move, look at how the values it uses were set further up: a ternary
and an if/else give the same instructions there but not the same order later, like the statement counts of
docs/symptoms/2026-11-11-0000-commutative-load-order-follows-the-accesses-before-an-operands-first-use.md.
