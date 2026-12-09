# 2026-11-15: two game drafts accepted with FAKEMATCH tags (asm3)

**Done.** The last 30 of the game's 60 drafts, ranked by rank-drafts.py; those with a live claim (612f90, 720640,
738b20 zsrv's ivsr; 604500, 63e990 zsrv's ehstate; 6d85f0 SalihOPP) and zsrv's Vehicle.cpp and Automobile.cpp drafts
were left alone. Two now match, each with only invented parts tagged:

- 6feda0 CCustomRoadsignMgr::CreateRoadsignAtomicA: v1tv's measured pad, 40 `float fDummyN = 0.0f;` locals each
  incremented once, ahead of the vertex loop. They give the pool of C2 temporaries that orders the translation's
  adds. FAKEMATCH #2671.
- 606ba0 CPedAcquaintanceScanner::AddAcquaintanceEvent: the BadlyLit arm in two nested `do { } while (0);` loops,
  which raise the site's estimated frequency 100 times so that cl inlines BadlyLit's constructor as the original does
  (with `__forceinline` it was already 0 masked, but that breaks CloneEditable's out-of-line call). Its funclet
  (eh_unwind_606ba0_0) goes with it. FAKEMATCH #2672.

**Tried, not reached** (one line each in the draft's comment): 627600 (an invented guard keeps FIXED_RHS's copy
but leaves its test), 68dc60 (the volatile store moved behind the partner loop by goto: the optimiser lays the
block out after its goto), 72cae0 (a debug reader as #2550's join folds too early), 714650 (ch5's `* 1.0f` probes
per argument stop at +537), 723750 (locals don't open the globals' pool), 70e1c0 (volatile colour reads: worse).

**Learned:** a `do ... while (0)` is a loop to C2's frequency estimator, so it multiplies an inline site's frequency
by ten with no code (symptom 2026-11-15-2040).
