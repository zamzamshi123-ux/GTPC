# 2026-11-14: solo22, the logging compiler's internal compiler error

**Done:** reproduced solo19's C1001 from the logging compiler on its scratch files: it only happens without
`/d2Fg` (solo19's scratch folder has listings and no logs), never with the stock `C2.DLL`. Patching with each
of the x87/scheduler, block layout, operand order and frame sections left out, and then with each of the frame's
jumps left out, pointed at the `FRAME_PACK_NEXT` hook. A duplicate-label check on every builder found two labels
defined twice in `build_frame`, `slot_done` and `arg_done`, both from `refused()`'s `{name}_done`, so two hooks'
"no log" jumps went into other hooks' tails (symptom 2026-11-14-0455). Renamed `refused()`'s labels and made
`Code.label` refuse a second definition.

**Checked:** the crashing files compile without a log to the stock compiler's objects, with a log to the same
objects, and the logs and listings of 13 files (five game sources, three RenderWare under VC6, five scratch files)
are the same as before the fix but for pointer values that differ between two runs of the same copy. VC6's patched
`C2.DLL` hashes as before (3a26956c...), as its builders had no duplicate.

**Next:** none for the tool. A logging run without `/d2Fg` is now a quick way to get listings from many forms at once.
