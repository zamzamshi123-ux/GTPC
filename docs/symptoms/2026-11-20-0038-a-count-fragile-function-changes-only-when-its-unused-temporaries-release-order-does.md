# A count-fragile function changes only when its unused temporaries' release order does, so one log predicts it

Family: locals

**Symptom:** a header change moves a count-fragile function ([count-fragile
functions](../decompiling.md#count-fragile-functions)), and every check of a candidate payment means a full build or a
`try-func.py` sweep of each unit it reaches. The windows also seem to move with main.

**Seen (crB, 2026-11-20, on 95b07ad32):** the serial reaches these functions' code in one way only: the order in which C2
lets go of the temporaries no code uses (the `refs=0` lines of the logging compiler, docs/decompiling.md#symbol-numbers).
All 11 fragile units were compiled with the logging compiler at the 64 top-of-file shifts (704 compiles, 15 functions), and
each function's asm with its numbers masked was compared with shift 0's:
- The logged release order at every shift is the one worked out from the shift-0 log alone: sort the `refs=0` lines by
  `(key mod 64, newest id first)`, with each symbol's key (its serial) plus the shift and each constant's key (its value)
  unchanged. That held for all 15 functions at all 64 shifts, and for 256 more compiles of Camera.cpp with 0 to 63 externs
  after its includes, which move gHandShaker, gHCM and the body's literals and statics but not TheText, TheCamera or
  CVector::CVector.
- No release order ever came with two different asms (0 of 960 function-shifts, 0 of 256 at Camera.cpp's includes). So for
  these functions nothing else feeds the serial into the code: no register or scheduler hash, no CSE order.
- It's not the function's own serial. In a scratch unit (an unrolled store of 5, 6 and 7, `h(gArr, a)`, two loops of calls),
  externs between `gArr` and the function renumber the function, its parameters and its locals and change nothing; externs
  ahead of `gArr` move its temporary from bucket 15 to 3, ahead of the constants, and the parameters' live ranges take the
  freed ids in the other order (`_m$ _n$ _q$ _p$` ids 4 3 5 2 at bucket 15, 3 2 4 5 at bucket 3). Only symbols whose
  temporary ends up unused count, each by its serial mod 64 against the unused constants' values mod 64, so the window is
  fixed in buckets by the function's own code: Process_DW_CamManCam (51b120) needs gHandShaker in buckets 21 to 63 now, as
  on 2026-11-12 (11-12-1240), and AllocateDefaultTasks (5f8180) needs CTaskComplexSequence's constructor in 0 to 5. Main
  only moves where the key sits.
- The rule "bytes kept while the release order is shift 0's" never said keep where the asm differed (323 keeps, 0 wrong),
  and gives 5f8180, 51b120 and 49b6a0's windows exactly. It misses crossings that don't matter, so a function with two
  separate good regions (51a740, 518500, 55a780, 430050, 6f8170, 51b850) needs its sweep's labels: every release order
  a 64-shift sweep sees, labelled kept or not, is a lookup table that stays true while the function's code doesn't change.
  The orders that decide a one-window function: 5f8180 the constructor before the constant 5; 51b120 the constant 21 before
  gHandShaker; 4e6c30 AudioEngine before 48; 4c2610 `"CompPotPedCollResp"` before 1207; 518500 TheText and `"BUSTED"`
  before -129.
- `try-func.py`'s DIFFERS for `PlayLoadedDialogue` (4e6f60) at shifts 4 to 16 is a cascade: its own asm is shift 0's there,
  and the unit's 9 failures at shift 4 start with FinishedPlayingScannerDialogue (4e6c30), whose wrong data aliases follow
  (`?AE_PS_GAP_BETWEEN_SCANNER_DIALOGUE@@3HA -> 8b008c81`). 4e6f60's own asm keeps at shifts 0-16, 32-43 and 59-63.

**Try:** before building a payment, log each fragile unit once (`logging-cl.py` with the build's flags and its empty PCH,
`/d2Fg`), take the function's `refs=0` lines, add each edit's count to the keys declared after it in that unit (where a
header first comes in against where each key is declared: `/E` of the unit), and sort as above. If the order is one a sweep
saw keep the bytes, it keeps them; if it's a new order, try-func it. A key born in the .cpp (a literal, a static, a
file-level global) moves with every header; a key declared in a header moves only with what comes ahead of it in that unit.
To read a unit with several fragile functions, compare each function's asm, not try-func's verdict, past the first one that
differs.
