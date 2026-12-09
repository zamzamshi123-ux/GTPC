# A late temporary against two front-end temporaries needs a rank window, not an equality

Family: order

**Symptom:** one late temporary (`tvN`, ranked 64N) is added to a run of the front end's `$T`s (ranked 32n), and the
original puts tv first up to one site and `$T` first after it (45f380's GetSlot flag tests, `test byte ptr [edx + eax]`
against `[eax + edx]`). Solving it as `64N = 32n` for one `$T` over-constrains it: the two `$T`s at the turn can sit in
different pools of 32 (1182 and 1280 here), so any tv between them works.

**Try:** measure, per variant, the tv's number and the `$T` at each site from the commute lines (the last `add tv $T`
line for each source line). What moved them in 45f380:

- a dead `if (bDebug)` block's terms are EARLY temporaries: they move every late temporary by whole pools of 32
  (about 4 nodes per `pPacket[k]` term; 33 terms gave 5 pools, 40 in one statement 6);
- named locals (assigned, even unused or inside the dead block) move only the `$T`s, by one each plus a pool jump now
  and then (3 locals moved case 18's argument `$T` from 1084 to 1280);
- brackets round integer calls or bare locals add no walk temporaries, so with no float arithmetic ahead of a site the
  late numbers only move by 32.

Sweep both counts with a logging compile per variant (about 10 s) before reaching for exact equalities.
(f45, 45f380: 21 -> 8 masked with a 3-local, 33-term probe; draft.)
