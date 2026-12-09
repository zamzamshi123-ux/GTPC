# last2: 7086b0 CastShadowEntityXY matched with count brackets; 557530 untouched

- 7086b0 `CShadows::CastShadowEntityXY` MATCHED (accepted, FAKEMATCH #2735). From #2727's 2 masked: two float brackets
  ahead of the Tri loop (+2 to the function walk: the plane's `[tv+0]` mod 4 = 3 ranks above Tri*10's temp) and two in
  the first two closing cuts' `Distance` (+2 after it, edges back to 0 mod 4) fixed the plane read; four brackets in the
  plane-z loop (52 late temps each, all after the edges) took the bunch copy's `C*12` temp from 8235 to 8443 (mod 1024 =
  251 > 238), fixing the `lea`. rank-drafts then said 0, but try-func showed six `.bss` relocation offsets off by 4: the
  second closing cut's y-first store order was a masked swap. Android's x-first order with two brackets in that cut
  matches. wl12a's dead read and `bDebug` are no longer needed and were dropped. Single and paired removals of each
  bracket break it (1 to 2535 bytes); three plane-z brackets aren't enough, four or five are.
- 557530 `CRope::Update`: not worked on (time); its #2727 notes stand.

Symptom: 2026-11-16-0020-rank-drafts-hides-a-swapped-member-pair-and-brackets-count-late-temps.md. Scripts in the
worktree's build/w12/ (var.py with tvm.py temp-phase counts, tfv.py try-func variant runner, shb2.py/shz.py/cutforms.py
specs).
