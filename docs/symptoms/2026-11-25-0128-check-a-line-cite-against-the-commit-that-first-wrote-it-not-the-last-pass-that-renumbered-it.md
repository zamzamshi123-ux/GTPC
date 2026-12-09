# Check a line cite against the commit that first wrote it, not the last pass that renumbered it

Family: tools

**Symptom:** a `File.cpp:NNN` cite in docs/symptoms names code that isn't on that line, yet the line's text is the same
as at the commit that last touched the cite. Camera.cpp:12692-12714 in
[11-21-1958](2026-11-21-1958-expand-min-and-max-before-counting-a-functions-inlined-helper-records-as-a-macro-names-each-argument-twice.md)
was first written as 13899-13921, and doc49's re-point pass then mapped it to a block that was already something else.
So a check against doc49's commit found nothing wrong. cite1 found 27 like it, most of them carctrl.cpp cites up to a
dozen lines off after an earlier mapping.

**Try:** to check a cite, follow it back through the doc's history (`git log -- <doc>`, the same cite in each version)
to the version that first wrote it. Read the cited block there and compare it with the prose. If the block holds what
the prose names, find that text on current main and re-point the cite. In a journal entry, add `(at <that commit>)`
instead. If the block doesn't hold it, the cite is libGTASA's or Android's, or it was off when written: don't move it.
A re-point pass should map each cite by its text at the writing commit, not by a line mapping from the last commit
(cite1's kit: `~/.cache/gtasa-pc/fm/cite1/`).
