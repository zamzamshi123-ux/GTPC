# inl606: why 606ba0 inlines BadlyLit's constructor and CloneEditable doesn't

Took only `CPedAcquaintanceScanner::AddAcquaintanceEvent` (606ba0, 39 masked after #2560) to explain the one gap
#2560 left: the original expands `CEventAcquaintancePedHateBadlyLit`'s constructor there and calls it from
`CloneEditable` (5ff2e0).

- Logging cl: CloneEditable's site f = 0.5, early 99 (cost 108 - 1 - 8), weighted 113; 606ba0's f = 1/48, early 50
  (108 - 1 - 17 - 40), weighted 385. The 40 is C2's constant-argument bonus, read in C2 (`inl_arg_bonus` 10771831,
  107746dd; tests recorded by 1071b759). The split needs early <= 13 at 606ba0 and c >= 65 at CloneEditable: a bonus of
  at least cost - 31.
- Ten constructor bodies measured (symptom 2026-11-15-0218): every `if` form gives a bonus of 40-50; two ternaries
  give 66 and exactly the original's verdicts, but they drop the zero vector's copy at 606ba0 and break 5ff250's
  out-of-line copy, and libGTASA's line table shows Android's if form. So no natural body was found; 606ba0 stays a
  draft at 39.
- Left unread: a caller-level flag (bit 0x40000000 at the caller record's +84h) adds cost * the callee's share of
  stores through a pointer parameter to the bonus. It's off in every site here; finding what sets it is the next step.
- IDA copy with these names: ~/.cache/gtasa-pc/ida/inl606/C2.DLL.i64. Variant harness:
  build/inl606/{lc.sh,v.sh,inc/*.inc} in the worktree (scratch, not committed).
