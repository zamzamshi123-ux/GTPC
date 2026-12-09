# 2026-11-15: where cl 13 puts callee-saved saves, read in C2 (saveplace)

**Done.** I read the save placement in a copy of C2.DLL: `sw_place_saves` 1077a3fe, called from the prologue builder
1075e866 (mdmisc.c) after register allocation and before the epilogue builder 10758cab. I checked the rule on six tiny
cases and with log hooks: each round's per-block register regions, each register's save and restore points, and every
push and pop it inserts. The hooks went into this worktree's logging C2.DLL only and were restored afterwards. Applied
to 4e6550 `CAEPedSpeechAudioEntity::AddSayEvent`, which now **matches** with Android's `||` probability/event test
written as two ifs. New symptom: 2026-11-15-0655-*.

**Learned.**
- The rule is in the symptom. Briefly: a register's region is the blocks between a use and a use. Its save goes where
  the region is entered, its restore where the region is left. Several save points go up to a dominating block. Several
  restore points stay separate only if the post-dominating exit isn't fallen into from outside the region; otherwise
  the restore moves into the exit and the save climbs to the entry. Partly overlapping regions are made to nest.
- AddSayEvent's log in round 2 had ebx's restores at its in-region returns (blocks 28 to 79). The `||` return of line
  151 (block 80) was laid out last and fell into the exit (block 81), but it lies outside ebx's region, which starts at
  line 157. So round 3 moved ebx's restore into the exit, and round 4 moved its save to the entry; ebp followed. edi's
  region does contain block 80, so edi stayed late.
- Q2, where a spilled range's store goes: only located. `colour_spill_dropped_ranges` 1074d99c ends in
  `spill_store_after_defs` 1074e05d. That routine walks each block backwards and puts a store right after a def of a
  split range whose memory home is still wanted below it or out of the block. 1074e41d rewrites the pieces. I didn't
  check this on cases, so 6cf1a0 (`CTrailer::SetupSuspensionLines`) is unchanged and released.
- A grep of the other drafts for push or prologue positions found none still open with a save-placement gap. 606ba0's
  is its inline verdict, and 62e540 already matches.

**Next.** Q2: hook 1074e05d's store insertion (10718f5f) and the live-out-to-memory set (block +58h) and check them on a
spilled range used in an if and in a loop after it, then return to 6cf1a0.
