# 2026-11-25: line cites re-pointed after the #3750 reorders (cite1)

**Done:** the #3750 definition-order passes (Almamu's ord* PRs, our #4106-#4113, aud57's #4115) moved whole functions
inside our source files, so many `File.cpp:NNN` cites in docs/symptoms and docs/journal named lines that now hold other
code. doc49 (#4114) listed about 50. This pass swept every cite of one of our source files in both folders, not only
that list, on main 7a22ac989 (#4115 in):

- 1635 cites (1828 line numbers or ranges) in 377 files;
- 680 unchanged: the cited text is the same as when the cite was written;
- 332 re-pointed in docs/symptoms to the line where the same text is now, found by matching the text (a block match, or
  the same function by hand where the text occurs more than once), never by line arithmetic;
- 284 pinned with `(at <commit>)`: every stale cite of ours in docs/journal (245), so entries keep their meaning, and 39
  in docs/symptoms whose code is gone or changed (a FAKEMATCH tag turned into a note under the 2026-11-24 ruling, a pad
  paid off, a declaration moved home, a helper removed). The commit is the one that wrote the cite, where it was right;
- 7 kept as written: the cited comment is still on those lines, with edited text;
- 6 already pinned in their text ("at 7d6acca58", "on #3718's branch", "after that PR");
- 326 left: 116 are libGTASA's or Android's lines (rows, DWARF decl lines, "Android's X.cpp:N", "its X.cpp:N") or name
  both ours and Android's, and 210 didn't match the prose even at the commit that wrote them (most are libGTASA rows
  without a marker word, the rest were off when written), so there's nothing to re-point them from.

A cite counts as ours when the block it named at its writing commit holds an identifier, a backticked span or a
FAKEMATCH issue number from the prose around it. The writing commit is the one that added that cite string to the doc;
where an earlier docs pass had re-pointed it (doc4x's repoint3.py), the cite was followed back to the commit that first
wrote it, which found 27 more that the earlier passes had carried forward with a stale number (Camera.cpp:12692-12714,
the carctrl.cpp cites of 11-23-1432/1635/2320, and others).

Bare follow-on numbers next to a cite (`Bike.cpp:1427 and 1531`, `mblur.cpp:17 and :20`, `Camera.cpp:485 and :492`) were
re-pointed by hand. Items the edits pushed past 120 columns were re-wrapped; items that were already longer, and tables,
weren't.

Checks: `tools/foldsymptoms.py --dry-run` refuses the same 8 files as before, none of them changed here; every relative
link in the 138 changed files resolves; `build.py` ends in `matches` on the branch.

**Learned:** a cite that looks unchanged can still be stale. If an earlier pass re-pointed it by a line mapping, the
number it carries can already be wrong at that pass's commit, and comparing against that commit shows nothing. See
[the symptom](../symptoms/2026-11-25-0128-check-a-line-cite-against-the-commit-that-first-wrote-it-not-the-last-pass-that-renumbered-it.md).

**Next:** the 210 cites that didn't match the prose at their writing commit could use a second look, one by one.
Rows and DWARF lines should be marked as libGTASA's in the prose. The kit is in `~/.cache/gtasa-pc/fm/cite1/`
(sweep.py, analyze.py, pass3.py, decide.py, rewrap_new.py).
