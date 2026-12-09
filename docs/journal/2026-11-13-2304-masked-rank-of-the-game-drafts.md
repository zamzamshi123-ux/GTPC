# 2026-11-13: mrank, the game drafts ranked by a register-masked diff (#50)

## Done

- **Ranking.** Every cl 13 game draft (124 rows in src/Game) compiled with the logging compiler, the build's flags,
  /DNONMATCHING and /FAsc, and diffed against the original instruction by instruction with general registers, jump and
  call targets, relocated addresses and fs:[] masked (stack offsets and constants kept). The /FAsc listing maps each
  differing instruction to its source line. The table, closest first, is outside the repository
  (`~/.cache/gtasa-pc/nearmiss/masked-rank.txt`), and the scripts are in `~/.cache/gtasa-pc/helpers/mrank/`
  (lcall.sh, mrank.py, side.py for one function side by side with source lines, var.py for variants).
- **CPlayerInfo::Process (56f8d0) matches.** It was 5971 bytes off but 6 masked instructions: only the taxi fare's
  Score load sat after the division. Android's while loop is the original (update to symptom 2026-11-08-1845). Its draft
  comment said the loop had been tried, but under the other fixes of the time.
- Notes added, no change: 6d05e0 (Android's gear-arm order, fMult per arm), 4f0000 (Android's unpaused arm), 469390
  (a block-scope flag doesn't keep a case's UpdateCompareFlag tail from merging).

## Learned

- Bytes at equal offsets and the masked count often disagree by two orders of magnitude: 575130 (2143 bytes, 8
  instructions), 627600 (405, 2), 4cc970 (764, 3), 4caae0 (592, 6), 6d05e0 (528, 7), 629920 (920, 12).
- Most of the closest drafts already have statement-level notes in their comments. What worked here was retrying
  Android's text for the one statement the masked diff points at, even where a comment says it was tried.
- The diff counts a moved block as a deletion plus an insertion (40cba0's 77 is block layout), and capstone stops at data
  inside code (614720): read side.py before trusting a large count.
