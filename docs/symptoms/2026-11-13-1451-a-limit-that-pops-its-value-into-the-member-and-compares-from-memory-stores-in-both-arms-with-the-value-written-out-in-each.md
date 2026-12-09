# A limit that pops its value into the member and compares from memory stores in both arms, with the value written out in each

Folded into docs/decompiling.md#floats on 2026-11-14.

Family: floats

**Symptom:** a float limited to 0..1 into a struct member. The original tests the sum against 1.0 on the x87 stack and
then either stores 1.0 as an immediate and jumps past the test against 0, or pops the sum into the member (`fstp
[m]`) and compares 0 with the member from memory (`fld 0.0 / fcomp [m]`). Ours keeps the sum on the stack through the
second test: `fst [m] / fld 0.0 / fcomp st(1) / fnstsw ax / fstp st(0)`. `FxEmitterBP_c::Render` (4a2c40), the three
smoke colours, 1653 bytes (the lengths differ, so everything after moves). `CMaths::Min(1.0f, x)`, `Max`, Android's
two ternaries, a local for the sum and an if/else chain on the stored value had been tried.

**Try:** an `if`/`else` that stores to the member in each arm, with the sum written out in the test and again in the
`else`, and no local for it:

```cpp
if (1.0f < renderInfo.smokeRed / 255.0f + bright)
    fxMults.m_red = 1.0f;
else
    fxMults.m_red = renderInfo.smokeRed / 255.0f + bright;
if (0.0f > fxMults.m_red)
    fxMults.m_red = 0.0f;
```

cl works the sum out once all the same. With `float f = ...;` and the same `if`/`else` on `f` nothing changes (1653
bytes): a named value stays on the stack for the next test, an expression's second copy is popped into the member.
Android's ternaries write the sum twice too, but select on the stack and store once. The same family as
docs/symptoms/2026-11-13-0813-a-limit-stored-in-both-arms-*, where the sign was an integer copy of the local in one arm.
