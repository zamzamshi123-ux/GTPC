# ga5: valued-locals probes on the Peds and Task drafts

## Done

- 6946a0 `CEntitySeekPosCalculatorXYOffset::ComputeEntitySeekPos` (TaskSeekEntity.cpp, #267) matches with seven dead,
  initialised locals (FAKEMATCH #1790). The count goes modulo 8 here: 7, 15 and 23 match, 1 to 6, 8, 9 and 11 don't,
  where docs/symptoms/2026-11-09-1505's 71afc0 went modulo 4. A `const CVector &` for the position counts as one.

## Tried, left

0 to 7 valued dead locals at the top of the body of 20 more drafts: 5fc4a0, 6098f0, 6997e0, 5ea220, 683ad0, 685170,
6085e0, 650bb0, 673540, 665760, 68dc60, 61e3f0, 61d0b0, 62e540, 62df20, 62b150, 629920, 639530, 6488f0 and 4c0bd0.
None matched or came closer than its draft: the count changed nothing in 14 of them, and only made 5ea220, 683ad0,
673540, 665760, 4c0bd0 and 5fc4a0 (one count) worse.

## Learned

- Sweeps of the valued-locals count that stop at 5 can miss a function that wants 6 or 7.
