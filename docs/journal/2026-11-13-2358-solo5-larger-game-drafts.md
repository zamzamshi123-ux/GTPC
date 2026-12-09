# 2026-11-13: solo5, the larger game drafts by the masked sequence diff (#266, #10)

## Done

- **Ranking.** Every src/Game nonmatching row through try-func --diff and the register-masked, scaled sequence diff
  (117 rows; the scripts are solo1's rank.py and ch27's sd.py, outside the repository). The 20-300 band has about 45
  drafts outside zyqvolt's and SalihOPP's files and the carctrl.cpp and Vehicle/Automobile/Bike/Collision drafts zsrv
  holds; all have several passes in their comments.
- **CTaskComplexFacial::ControlSubTask (690fc0) matches.** 442 bytes, 44 masked instructions. The asm's
  `xor bl, bl` at the end of the facial test's arm and `test bl, bl` after `m_request = -1` are a flag: true ahead of the
  test, cleared in the arm, tested after the statements both paths share. That flag's `true` is the 1 the original kept
  in ebx, which the draft's comment had as the register difference. Then the stop-all arm's two clears in the original's
  store order. Android's if/else and its store order differ: noted in the PR for the Android project.
- **CStreaming::RequestModelStream (40cba0)**, note only: the blocks log shows why the breaks' block is pulled after the
  anim test (nothing falls into it, as the `totalSize -= size` exit skips the fill's reload of i, which is edx here and
  eax in the original). Android's outer `if (index != -1)`, its unused locals and a while fill change nothing.

## Learned

- A constant 1 the original keeps in a callee-saved register, where the draft keeps 0, can be a bool's initialiser:
  look for its low byte cleared and tested further on (symptom 2026-11-13-2358).

## Next

- The other drafts in the band whose comments name a register holding a constant the draft doesn't have.
