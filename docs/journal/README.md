# Journal

A dated log of work done, findings and decisions: one file per entry, so pull requests never edit the same file. Each entry:
what was done, what was learned, what was decided and why, and what's next.

- **Newest last**: `ls docs/journal | tail`. Entries are named `YYYY-MM-DD-HHMM-<slug>.md` (UTC, the time you write it), so
  they sort by time. Take the date from the clock, `date -u +%Y-%m-%d-%H%M`, and don't work it out or carry it on from the
  previous entry.
- Start with `# YYYY-MM-DD: <title>`, then **Done**, **Learned**, **Decided**, **Next** as needed.
- The journal is history: when a finding turns out wrong, fix the docs and add a note to the old entry rather than deleting
  it. It's the docs and [symptoms/](../symptoms/README.md) that say what's true now: a finding someone would need goes there
  too, not only here.
