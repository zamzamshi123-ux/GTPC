# A for loop's entry test numbers its compare ahead of the body

Family: order

**Symptom:** a product's operands in a loop body rank the wrong way round because its `tv`s (late temporaries, numbered
by the function value-numbering walk in IL order, one per new expression) are a few too high, and every byte-neutral
bracket you could drop is gone. A float bracket never helps here: it costs one late temporary and two early ones, and
the early class is often exactly full.

**Try:** cl lowers `for (i = 0; i < 12; i++)` with an entry test ahead of the body (folded away later, so the bytes
don't show it), and the walk meets that compare first: each for loop puts one late temporary (its `i < 12` compare)
ahead of the body. Written as `i = 0; do { ... i++; } while (i < 12);` the same loop compiles to the same bytes with
the compare numbered after the body: one late temporary fewer ahead of it, and two early temporaries fewer for the whole
function. In `CMenuManager::PrintMap` (575130) the section loop's two for loops as do-whiles moved cvt(i + 1) from
tv1541 to tv1539 and fixed the CRect's third product (8 -> 4 masked, draft, the do-whiles marked INVENTED). The zone
loop, after the test, as do-whiles changes no late temporary ahead of the test but frees 4 early slots for two brackets.
The do-while is an invented form: tag it (and only use it with a constant trip count, where the for loop's test folds).
