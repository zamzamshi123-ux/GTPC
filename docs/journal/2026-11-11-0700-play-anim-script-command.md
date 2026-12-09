# The script's PlayAnimScriptCommand

## Done

- `CRunningScript::PlayAnimScriptCommand` (470150, #6) is equivalent, from Android's source, in `script11.cpp`.
  `config/functions.csv` lists it under `Physical.cpp`, but it's the helper behind TASK_PLAY_ANIM and the three
  variants of it, which Android has at the top of `script11.cpp`.
- SecuROM moved it: the base has a long `push 8`, a long `push 0` and a `mov ecx, ecx` there, so it can't match.
  Every other instruction is cl's.
- Where the PC differs from Android:
  - TASK_PLAY_ANIM and TASK_PLAY_ANIM_SECONDARY only collect their six parameters. They don't set the two flags back
    to their first values.
  - TASK_PLAY_ANIM_NON_INTERRUPTABLE clears `bInterruptable` before it collects. cl then shares the collect with the
    other two cases.
  - The sequence test is `ms_iActiveSequence >= 0`, where Android has `> -1`.

## Learned

- Android's flag stores in the first case and its collect-then-clear order give a 0x20f-byte function, with the flags
  in each other's registers. With the PC's cases it's the original's code at once.
