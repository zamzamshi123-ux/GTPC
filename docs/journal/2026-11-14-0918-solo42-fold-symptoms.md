# 2026-11-14: solo42, the findings of 2026-11-13 and 2026-11-14 folded into decompiling.md

## Done

Read all 323 symptom files of the two days that were on main when this started (105 directly, the rest through three digests read against the files where
they cited each other) and folded 302 of them into `docs/decompiling.md` by hand, as prose in the sections they belong
to rather than as table rows, each point short and linking its file. solo40's line-table section and its
symptom file (2026-11-14-0908), which landed meanwhile, went into the debug-info section as a paragraph, so 303 of 324
are folded. The files stay; each folded one has a
`Folded into docs/decompiling.md#<section> on 2026-11-14.` line under its title, and two superseded ones a
`Superseded by ...` line. `docs/symptoms/README.md` says so, and that `foldsymptoms.py` would still append them as rows.

New sections:

- **Closing a near miss**: ranking by the masked sequence diff (`sd.py`) and why `rank.py`'s cut at the last `ret`
  misranked; variant sweeps only count where the asm shows the form (9 files).
- **The original's debug info** (27): `locals.py`, `lines.py --cols`, r15c clang, what columns, lexical blocks, line
  order, line 0 and location lists show, the tabs-or-spaces caveat, what it can't prove. **CMaths::Min and Max** (6):
  the original's `if` and two returns from the line table, the header's ternary still FAKEMATCH #2426, the macros.
- **Statements the asm shows**, with Android's unused declarations (9), tests and branches (18, the byte flag tested
  after a join among them), reads and arguments (12), floats (9), loops and 16-bit values (13), constants and data (10).
- **cl 13's inliner weights** (6): the `weighted` formula, the frequency table, `||` costing 4, inline-call arguments 3.
- **Count-fragile functions** (9) under Symbol numbers: pins, `/FI` sweeps, header symbol counts, the locals count.
- **Exception handling's aliases** (3) under The stack frame: solo23's and solo27's rule, the `frame alias` line.
- **Inline copies and function order** (9): copies placed by file, body-less accessors, VC6's emission order.

Added to: the logging compiler (stale `C2.DLL`, the C1001 fix), VC6's inliner (11; the 175 rule narrowed), the register
allocator (26), the scheduler (19: regions of 82 nodes, `#615` nodes, two issues a cycle), VC6's scheduler (5), the
block layout (26: the jump-list rules, what a layout says the source was), VC6's block layout (6), operand order (27:
C2's two numbering passes from #2421, `$T` against `tv`), VC6's operand order (8), the stack frame (24), dual matches
(4: Steam as a second witness, only for rewritten functions), the rewritten forms (2), static initialisers (1) and
things that look like bugs (`build.py`'s offsets are file offsets).

## Not folded (21)

- Open or unconfirmed in the file itself: 0404-a-late-register-save (no form found), 0707 (merge unconfirmed),
  0756-a-compares (no logged stage shows it), 1214-an-early-return-after-a-loop, 1316-a-conversion (measured, not a
  fix), 1522 (not yet a match), 1533 (form not found), 1738 (form not found), 1821-vc6 (statement order open),
  2026-11-14-0447 (form not found), 2026-11-14-0621 (partial).
- One function's tricks with no general rule: 0111-two-flags (a grid of orders), 0407-a-member-zeroed, 0922-a-named-byte
  (still a draft), 1316-a-reference-local (one byte, not in its PR), 2343 (FAKEMATCH #2335), 2026-11-14-0147-a-call
  (FAKEMATCH #2356), 2026-11-14-0343-copy-order.
- Superseded or corrected, and not folded for that reason: 0008-what-only-a-named-local-gives (its "take the local as
  the original's" is contradicted by 2026-11-14-0434-a-local and -0751: without a DWARF local the asm isn't evidence,
  and #2396/#2397 replaced those locals); 1344-the-layout-pass-copies (resolved by 1511-a-constant-kept: the callee was
  `inline`); 1428-every-comparison (its kept flip was wrong, 1445-a-comparison).

## Learned

What looked contradictory, and how it was written:

- 0148 (the last declared address-taken local) is replaced by 0515 (the last scope group) and narrowed by 0602 (calls
  inside an EH state get their state's group); only the last two are in the text.
- 0741 (Min/Max "an if and else") against 0755 ("an if and two returns", the same rows with or without `else`), with
  different counts as they were measured on different bases: the text gives 0755's.
- 0308 says the locals count works through the allocator's tie-break, not symbol numbers; 0627 and 1448 say probes
  move the locals' pool numbers and so operand order. Both are measured, on different symptoms: the text keeps them in
  separate places (count-fragile functions, operand order).
- 1532 said a second bracket round the same thing is no VC6 node; 1634 says that only holds for leaves. The text gives
  1634's.
- 0029 ("one temporary per paren") against 0010 (one pair moving numbers by 9 or 10): 0716's two passes and 32-pools
  explain both.
- The `$T` period is 8 in 1606 and "4 or 8" in 1609; VC6's `tv` is mod 4. These are different temporaries.
- 20 links in the existing symptom tables are bare file names of files folded and deleted long ago; they were broken
  before this and are left.

## Next

- `foldsymptoms.py` should skip files with a `Folded into` or `Superseded by` line before its next run.
- rank.py and sd.py live in helpers folders, not `tools/`; if the sequence diff is to be the ranking, it belongs in
  `tools/`.
