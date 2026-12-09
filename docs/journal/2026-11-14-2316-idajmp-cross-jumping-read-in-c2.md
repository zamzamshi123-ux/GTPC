# 2026-11-14: idajmp, cl 13's cross-jumping read in C2.DLL

**Done**
- Read the jump optimiser's tail merging in a copy of cl 13's `C2.DLL` (IDA notes and names in
  `/home/owner/.cache/gtasa-pc/ida/jmp/NOTES.md`): `10755fcc` walks the instructions in order each pass (up to 17),
  tries `merge sunk` (`1075353a`) at each unconditional `jmp` and the tail merges (`107522a1` -> `10779cff`) at each
  label, for all of that label's jumps at once, in the order of its jump list (front = attached last, as `make_jump`
  `107074f7` and `retarget_jump` `10707aa3` both push on the front). The decision for a pair, the byte cost and the
  table-jump exception are in the symptom file 2026-11-14-2316-*.
- Built a hook for the logging compiler (same directory, `hook/`, installed into a worktree's
  `build/logging-cl/BIN/C2.DLL` only): it logs each label's jump list, each pair with its matched length, where the
  backward walk stopped, the copy's cost, the verdict and the swap, and every `sunk` attempt. It confirmed the reading on
  tiny cases (19 bytes no, 24 yes, 15 no, 20 no; a first case after the table jump kept against a fallen-into copy as P
  and swapped away as the second case) and on 627600, 747eb0 and 72cae0's logs.
- Applied it to the drafts:
  - 627600 `LookForTarget`: FIXED_RHS's own `mov al, 3; jmp` survives only if its `jmp` is ahead of
    START_FROM_RHS's and AI_SIDE's `mov al, 3` copies in the end label's list while its copy sits right after the table
    jump. Breaks are attached in source order and AI_SIDE's arm is threaded in front of all breaks; making that arm a
    `break` and writing FIXED_RHS after AI_SIDE puts its `jmp` in front, but then cl lays it out after AI_SIDE's last
    `jmp` and it's swapped away. Fifteen case orders/forms through the model and the real file: none.
  - 747eb0 `MainWndProc`: the empty `WM_TIMER`/`0x20a` case's copy (after a `jmp`) merges into the first identical
    `return 0` in the epilogue's list, the latest in source (LBUTTONUP's). Falling from WM_CLOSE into it keeps one copy
    only while it stays after WM_CLOSE's body, but cl puts the third table's dispatch in front of it (stop at the table
    jump, merged). Five placements: none.
  - 72cae0 `ScanWorld`: sunk runs in instruction order and the i == iHighestY arm's region and the end label's both
    end in `fld; fsub; sub esp, 8; ...`, so it takes all nine; regions don't stop at labels or unconditional jumps, so a
    `?:` or a local for the Floor argument still gives n=9 (model), and plain-arm-falls-in forms move the loss to a
    tail merge (the arm's copy is after the loop's exit `jmp`). Not solved.
  - 46b460 and 63e990 aren't tail problems: 46b460's first differences are the ScriptParams/pool loads' order, 63e990's
    three permuted copies differ only in their scratch register (the rotation), so which ones are identical follows the
    allocator.

**Left / next**
- 627600, 747eb0 and 72cae0 have their notes in the draft comments. For each, the rule says which jump has to be
  attached last (627600, 747eb0) or which region has to end where (72cae0); the source shape that does it wasn't found.
- Not read: the optimiser's pre-register-allocation threading order (which inner label's jumps move first), the
  switch lowering's placement of a table's dispatch block, and `sunk`'s DAG builder (`10750f38`) in detail.
