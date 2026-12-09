# 2026-11-16: FlyingControl's x87 order from one late pool and one bracket (f6d)

**Done**
- `CVehicle::FlyingControl` (6d85f0), on top of #2875: 20 -> 1 (rank-drafts; 1 masked too), still a draft.
- The three dot products were commute order. From the `commute` lines (x numbered in pass 1, y and z in the late
  split) and the rank rules (h(n) = 32n ^ n>>11, a product first + 2 * second + 30h), a model of the 11 sums that read
  vecAirSpeed says the original's orders (Dodo and plane y, x, z; autogyro x, z, y) need every late-split number 33 to
  65 higher, with the pass-1 numbers free within +-150. That's one more pool of 32 opened ahead of the split.
- A dead `if (bDebug)` statement after the function's last line supplies it (one statement of five member products;
  four products give 8, five to twelve give 1). It's marked INVENTED in the draft. The Dodo copy's store order (y, x,
  z) follows from the sum's load order.
- The stall section's `add esp, 4` after Min: one more #615 node in the Min call's own scheduler region (the region
  before is capped at 82) issues it ahead of the Max argument's fstp. A bracket round the Min call gives it (marked
  INVENTED; libGTASA's 3847 has none).

**Learned**
- A named local (the DWARF's fCarGun) moves only the pass-1 numbers by one; the late split counts early temporaries,
  so a single dead statement with five member reads moves y and z by a whole pool.
- Dead probes with member reads (`m_vecMoveSpeed.x * k`) move the late pools; constants alone, `+= k` and plain
  assignments move nothing.

**Next**
- The fmul after MagnitudeSqr (capped Dodo region r10): the bracket's #615 (prio 60*1024, height 59) loses to
  `mov eax, [edi+8]` (67*1024, height 33). It needs that mov's height <= 29 or the #615's >= 67. Dodo brackets
  renumber later tvs (27-33 at every probe count), and the unbracketed product is 32-50.
- A backed source for the pool the probe stands in for: some statement the original wrote with more temporaries.
