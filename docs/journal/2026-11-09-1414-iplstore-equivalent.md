# 2026-11-09: CIplStore's seven drafts as equivalent (#7)

**Done:** `IncludeEntity`, `RequestIplAndIgnore`, `RemoveIplAndIgnore`, `RemoveIplWhenFarAway`, `RemoveIplSlot`,
`Shutdown` and `AddIplSlot` are recorded with `--equivalent`. The first six were drafts differing only in the base and
index of a pool flag read, in functions the crack moved. `AddIplSlot` also stored `loaded` and `required` after `bb`:
clearing them ahead of `bb.Init()` gives the original's store order, and what's left is the crack's padding, SIB byte,
`38 da` and junk after the `ret`.

**Left:** the rest of #7, unchanged.
