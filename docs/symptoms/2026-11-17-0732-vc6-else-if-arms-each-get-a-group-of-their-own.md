# VC6: the arms of an else-if chain each get a group of their own

Family: locals

**Symptom:** a variable set to a constant in every arm of an `if / else if / else` chain is in a register in the
SDK object (`mov eax, 1; jmp join` in each arm), but in our VC6 code only the first arm keeps it in a register. The
other arms store straight to its home (`mov [esp+10h], 2`), and the colour log shows `uses ... refs=0` for them.
Seen on `TriStripStripTris` (759790), with bestOffset set in the five arms of the edge tests.

**Try:** this happens when the variable is dropped together with 2 or more other ranges, so
`vc6split_GroupBlocksAndMark27` (C2 10743bda, see 2026-11-17-0445) groups the blocks. The grouping only runs when
3 or more ranges are dropped at once and the function has at least 100 blocks (the counter at 107ad5b8). It visits
blocks in IL order and only groups blocks that reference a dropped range. A block can join the group of a pred or a
succ that's already grouped, and the test blocks between the arms aren't grouped (they reference none of the dropped
ranges), while the join comes after the arms. So each arm opens a new group. The join then takes the first arm's
group through its first pred. Every other arm gets a kill marker at its entry (none of its preds is in its group)
and at its exit (its succ isn't either), so its def is a store to the home. Reordering the arms or the tests doesn't
change this. The register form needs the variable dropped in a round of 2 ranges or fewer, which skips the grouping,
or tests that reference a dropped range. That means changing an earlier pick, not the chain itself. On 759790,
the whole chain as one `?:`, the select forms, the testResult forms and moving bestSize or the select all left the
arms as they were. `~/.cache/gtasa-pc/ida/r759b/NOTES.md` has the pass details.
