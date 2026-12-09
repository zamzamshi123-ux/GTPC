# cl 13's cross-jumper ignores a do/while(0), unlike VC6's, so only where a jump is written, threaded or starts decides the kept copy

Family: flow

**Symptom:** a cl 13 game function keeps the wrong copy of an identical tail (a break or return tail merged into the
wrong arm), and VC6's fix, putting the deciding arm's copy in a `do { } while (0)`
([11-26-0320](2026-11-26-0320-vc6s-cross-jumper-keeps-the-later-arms-copy-once-that-copy-is-inside-a-do-while-0-so-only-the-deciding-arms-wrapper-matters.md),
#4167), looks like a readable lever.

**Try:** don't port it. cfl logged cl 13's jump lists and every cross-jump pair with a hooked C2
(`fm/cfl/hooked`; `fm/cfl/kit/fv.py`), on top of idajmp's exact rule
([11-14-2316](2026-11-14-2316-which-tail-copy-cross-jumping-keeps-the-exact-rule-with-byte-costs.md)):

- **do/while(0) is inert for cl 13's cross-jumper.** In an else-if chain of three arms ending
  `format = K; if (!chk(format)) return 0; pixel = P;` (#4167's shape), the earliest arm's copy is kept and the later
  arms jump into it after `push esi`. All five wrappings (none, arm 2, arm 1, arms 1 and 2, all three) give the same
  .cod (`fm/cfl/t/dw1.py`). In a switch of three `g(77); g(78); d = 3; break;` tails with code after the switch, the
  latest copy is kept whether the wrapper is on the first copy or the last, and with a `return 7;` case too (sw.py).
  The `while (0)` test is a class-L constant, gone before the jump optimiser runs. Its labels get no jumps, and the pair
  walk skips labels, so no jump list changes. In cl 13 game code a do/while(0) acts only through the inliner's raw-IL
  frequency (x10 per loop, #2672), never through layout or cross-jumping.
- **A `return` case keeps the earliest copy only when the switch's end is the function's exit.** With a statement after
  the switch, a `return 7;` case leaves the all-break order alone and the latest copy is kept (sw.py's ret against
  sw2.py's x_ret). That narrows [11-20-1028's return rule](2026-11-20-1028-any-return-inside-a-switch-makes-the-earliest-identical-break-tail-the-kept-copy.md)
  to switches whose end is the exit.
- **Also inert:** a block-scoped local in the case (`{ int8 v = 3; d = v; break; }`), braces round the case body, a named
  bool tested ahead of the tail, and a static class helper that inlines to a constant. Each gives the same merges as plain
  code (m1b.py, sw.py).
- **A `break` inside a do/while(0) in a case** adds a threaded jump, but its group is threaded where the walk reaches the
  do-while's end label, which is the case's own place. So it lands behind any later case's threaded arms.
- **A `goto` to a label before another case's break** is threaded with that case's arms and goes ahead of their jumps,
  so the goto's case keeps its copy and both others merge into it (sw.py's goto_first;
  [11-15-2119](2026-11-15-2119-a-case-left-by-a-goto-is-threaded-with-the-arms-it-joins-and-goes-ahead-of-their-jumps.md)).

So the levers are where a break or return jump is attached (source order: front-end jumps are attached in source order,
so they sit in the label's list in reverse), whether it is threaded and in which walk group (inner-if joins, gotos, and
returns when the switch's end is the exit), and where the copy starts (after a `jmp` or a table jump it is deleted with
no cost test; fallen into, it merges only above 20 bytes). Wrappers, scopes, locals, braces and constant helpers move
none of them.

Applied to the cluster (nothing changed): #2686's LookForTarget (627600) needs R's jump threaded at or after AI_SIDE's
join in walk order, and only a jump to a label there (the goto) does it. Every readable form tried on the real function
(block-scoped `int8 nRhs = 3`, braces, a do/while(0), one holding a break) is 393 bytes off, the same as a plain break.
#2672's AddAcquaintanceEvent (606ba0) reproduced in a 30-line model (t/hl.py): two do/while(0) inline `E::E` through the
frequency count, and a class inline helper holding the arm stays a call. #2303 and #2820 are inliner-frequency levers
only. #2726's unlock written in each fill arm is 954 bytes off (0x634 against 0x620).

A hooked C2 installs in any worktree: run `python3 ~/.cache/gtasa-pc/ida/jmp/hook/patch.py
build/logging-cl/BIN/C2.DLL.log0 <out>` with `PATCHER=<wt>/tools/patch-c2.py`, copy `<out>` over C2.DLL, and keep
logging runs serial. Run it sandboxed, as `$TMPDIR` differs outside.
