# 2026-11-30: (mscr) magic numbers: script8.cpp to script13.cpp (#4500, part of #4452)

## Done

- `Control/script.h` gains the task commands' time arguments (`SCRIPT_TIME_DEFAULT` -1, `SCRIPT_TIME_FOREVER` -2),
  the look-at's and seek's default times (`SCRIPT_LOOK_AT_TIME`, `SCRIPT_LOOK_AT_FOREVER`, `SCRIPT_SEEK_TIME`), the
  searchlight state's active bit (`SEARCHLIGHT_STATE_ACTIVE`, 0x80) and `NUM_CARDS_IN_DECK` (52).
- script8-script13 use them and #4503's / #4511's names: text label lengths, the find-the-ground z, speeds,
  node-search distances, the entity buffers, the searchlight handle's shift, the card shuffle, and the array loops
  of the suppressed and blocked car models, brains, waiting entities, resources, streamed scripts, connected LODs and
  attached anim groups.

## Learned

- The card shuffle's `i < 53` is `i < NUM_CARDS_IN_DECK + 1`, not `<= NUM_CARDS_IN_DECK`: the operator stays the
  same, so cl's compare does too.
- TASK_LOOK_AT_COORD's `-2` look time (999999, Android's value) differs from the other look-ats' (0x7fffffff), so
  it stays a literal next to script9's comment.
