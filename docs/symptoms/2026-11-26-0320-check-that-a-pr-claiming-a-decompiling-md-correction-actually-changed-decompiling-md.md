# Check that a PR claiming a decompiling.md correction actually changed decompiling.md

Family: tools

**Symptom:** a PR body or a symptom file says it corrects an entry in docs/decompiling.md, but the entry still says the
old thing. #4160's body said its 11-25-2255 file corrected decompiling.md's "Calls in a sum" entry, yet the PR never
touched decompiling.md. After #4160 closed #2356, the entry still blamed 6098f0's repeated `if (bMotionHasFatAnims)`
(FAKEMATCH #2356) for stopping the forwarding. The 6098f0 row of the symptom table still concluded that the base
"wasn't a plain local at that add".

**Try:** when auditing, list the PR's files (`gh pr view N --json files`, or `git show --stat` on the squash) and look
for docs/decompiling.md before accepting "corrects decompiling.md". aud69 found it missing and fixed both entries in
#4164, which links
[11-25-2255](2026-11-25-2255-a-call-result-forwarded-into-a-sum-can-be-the-leas-index-when-the-sums-other-operand-is-the-variable-it-assigns.md).
A symptom file doesn't correct an old entry by itself, because `tools/foldsymptoms.py` only appends rows and never
edits old ones. So a correction needs either the decompiling.md edit in the same PR or a symptom file that says which
entry is wrong ([README](README.md): "If one in the tables turns out to be wrong, add a file saying so"), and the PR
body should say which of the two it did.
