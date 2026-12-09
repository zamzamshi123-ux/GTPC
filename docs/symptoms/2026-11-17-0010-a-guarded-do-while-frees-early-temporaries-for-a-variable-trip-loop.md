# A guarded do-while frees early temporaries for a loop with a variable trip count

Family: order

**Symptom:** a draft needs a few more late temporaries (`tv`) ahead of some statement, and every float bracket you add
there opens another early pool, so every tv moves by 32. Each bracket costs one late and two early temporaries, the early
class is exactly full, and a `for` loop written as a do-while ahead of the statement only trades the same way the other
way round (one late for two early, symptom 2026-11-16-2305).

**Try:** free early slots AFTER the statement, where the late temporaries don't matter: early pools are numbered for the
whole function, and the late pools start after all of them. A `for` loop with a constant trip count can be written as a
do-while (#2961). One with a variable count can be written as `i = 0; if (n > 0) { do { ... i++; } while (i < n); }`,
which cl 13 compiles to the for loop's bytes, entry test included, and which still frees early temporaries. In
`CMenuManager::PrintMap` (575130) the legend's `for (i = 0; i < CRadar::MapLegendCounter; i++)` written that way gave
the two early slots that a fifth bracket ahead of the section test needed. The other legend loop
(`i < halfy + 3`) as a plain do-while changes the code, as it drops the entry test. Both forms are invented: tag them.

**Also:** seven or more `KeepIt(i);` probes in the section test's block move the test's and the CRect's last `$T`s into
a new c1 pool (1057/1061), which needs cvt(j + 1) at tv1553-1554. That's MORE late temporaries, not fewer, so the
requirement can be met by adding brackets, the cheap direction. When a draft needs N fewer late temporaries and nothing
removes them, check whether a probe that moves the `$T` side to the next pool turns the requirement into one for more.
