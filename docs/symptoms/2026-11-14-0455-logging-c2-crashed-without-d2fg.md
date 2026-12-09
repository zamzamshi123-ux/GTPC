# The logging C2.DLL stopped with C1001 when run without /d2Fg

Folded into docs/decompiling.md#the-logging-compiler on 2026-11-14.

Family: tools

**Symptom:** `logging-cl.py` without a `/d2Fg<file>` stops with `fatal error C1001: INTERNAL COMPILER ERROR (compiler
file '...\P2\main.c', line 146)` (or 180) on some functions, such as a loop whose locals are packed into a slot an
earlier one turned down (a `for` with `continue` and calls in both arms, or a loop testing a bool local twice), and
the listing ends before the first function. The stock `C2.DLL` and the logging one with a log open compile the same
file. Two labels in `build_frame` in `tools/patch-c2.py` had the same name as a label in `refused()`, so the
later one took both labels' jumps: `refused("slot")`'s "no log" jump in the `FRAME_PACK_NEXT` hook went to the
`FRAME_SLOT` hook's `slot_done` tail, which goes back into another function with the wrong stack, and the
`FRAME_ARG` hook's "no log" jump went to the `arg_next` hook's tail. Both only run without a log (or, for the first,
with a log and no "frame var" line open).

**Try:** fixed in solo22's pull request: `refused()`'s labels are `<name>_refused_done` and `<name>_refused_print`, and
`Code.label` now stops the patcher on a label defined twice. The scratch files that crashed compile without a log
to the stock compiler's objects, and the logs of five game files, three RenderWare files and five scratch files are
the same as before but for the pointer values (`#<n>` of a float constant, a `[esp-<n>]`) that change from run to
run anyway. VC6's patched `C2.DLL` is byte for byte what it was.
