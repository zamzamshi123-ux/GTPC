# After merging origin/main, check the merge changed no file main didn't touch, as a stale-file merge reverts silently

Family: tools

**Symptom:** a comment or tag that a branch commit added is missing on main after the PR merged, and nothing in the
PR's history says it was taken out. The build matches, as a comment changes no bytes.

**Try:** after each merge of origin/main into a branch, diff the merge against the branch commit before it, for the
files main didn't change:

```sh
git diff <pre-merge> <merge> -- <files main didn't touch since the merge base>    # must be empty
```

aud14 (#3678) found the case. stw's 0a94bc5e4 tagged Stats.cpp's `bHideStatUpdateMessages` position `FAKEMATCH
(#3667)`. Then #3665's branch merge 9e2bce34f, which merged d9c8d7b00 (already the merge base, so main had changed
nothing at all), changed Stats.cpp anyway. It put back the untagged comment from before 0a94bc5e4, and Stats.cpp was
the only file it touched:

```diff
-// FAKEMATCH (#3667): nothing backs this declaration's position (no DWARF, no Android text). It sits ahead of its first user
-// only because at the top of the file it puts ConstructStatLine one symbol out of its window (above)
+// PC only: ... There's
+// no DWARF for it, so where the original declared it is unknown; it's declared here, ahead of its first user. At the top of
```

The tag reached main missing, and main had the lever untagged until pay8 (#3676) removed the lever itself. A file
written from an older copy during the merge looks like part of the merge's resolution, so only this diff shows it.

**A squash can conflict with its own head (rvn3, #3753).** rvn3's branch merged sel2's PR head (#3747) and then added
"the rows can't tell" notes on the lines sel2 had changed. When #3747 landed as the squash fffacf257, merging
origin/main into rvn3 conflicted in all three files with such a note: FileLoader_overlay.cpp, PedModelInfo.cpp and
Automobile.cpp (merge 9f64fd68c). The merge base, 604ac6724, had neither change. Main's side had sel2's lines, and
the branch had the same lines plus a comment next to them. git sees two different edits of one hunk, even though
main's edit is already in the branch. Resolve each such conflict to the branch's side. Then check that the merge
changes nothing main's squash didn't already have:

```sh
git diff <pre-merge> HEAD --stat                       # empty when main brought only that squash
git rev-parse HEAD^{tree} <gated-commit>^{tree}         # two equal hashes: the gates' result still holds
```

For 9f64fd68c the diff against its first parent, 83ba40c8d, is empty. The tree is the one the gates passed.
