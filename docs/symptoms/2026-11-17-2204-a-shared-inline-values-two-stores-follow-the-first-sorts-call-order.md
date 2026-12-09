# One inline value stored to two temporaries: the stores follow the first sort's call order

Family: floats

**Symptom:** a product of two differences, each with a call and the same inlined getter, `(Call().x - GetX()) *
(Call().x - GetX())`. cl computes the getter's value once and stores it to both inline temporaries with `fst a; fstp b`.
Only that store order differs from the original: every load, register and slot is the same. In CPickup::Update
(457410), the regeneration branch at 45876f was the last two instructions off. A code-neutral statement before the line
turns round the final `commute` order. Then the stores match, but the two loads take the other call's pointer (`fld
[esi]` for `fld [edi]`).

**What decides it:** three choices, and the logging compiler shows two of them. The left temporary (`$T53100`, numbered
first) is always stored first. The *first* `commute` line for the product orders the two factors while their calls are
still in the tree (`(paren (sub [(op654 label ...)+0] $T...))`), and that order is the order the calls are made. The
first call's pointer goes to esi. The *last* `commute` line, with the calls' pointers as `tv`s (`[tv1412+0]`), says which
factor is computed first. The temporary it reads first gets the slot loaded first. With Android's text, the first sort
put the right factor first (`809.1215` against `809.11d3`): the two factors differ only in consecutive numbers, both the
temporaries' (1967/1968) and the call buffers' (28/29). The original has the left call first and the right factor
computed first. Brackets round the first `.x`, `((FindPlayerCoors(-1).x) - GetCoorsX())`, add a `paren`. In the first
sort that raises the left factor's high word to `80a`. In the last sort it moves the second call's `tv` up by one, to
1420, the same as 1412 mod 4, so the higher `$T` wins. The function matched, as FAKEMATCH #3091.

**Try:** when two stores of one value are the wrong way round, check the first `commute` line for the line, not only the
last. If the original's call order and computing order disagree in a way that consecutive numbers can't give, the
original's first sort saw a bigger left operand. Look for a bracket, a cast that stays a `paren`, or a heavier operand
on that side. A `(float)` cast of the float member did nothing here.
