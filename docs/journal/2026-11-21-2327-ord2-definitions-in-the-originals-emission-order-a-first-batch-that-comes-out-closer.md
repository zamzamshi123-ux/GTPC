# 2026-11-21: #3750 (ord2) definitions in the original's emission order, a first batch of files that come out closer

**Done:** moved function definitions (whole, with the comments right above them, nothing else changed) in 33 files,
which puts 243 of their 440 out-of-place functions in place (197 left; per file in the pull request). No byte of
the build changed; every gate passed. The before and after counts of `link7.py --compare` are in the pull request.

**Learned:** What's still out of place in these files is mostly functions cl holds back for a header inline
that isn't ready yet, which no definition order fixes
([symptom](../symptoms/2026-11-21-2244-cl-13-emits-a-function-after-the-files-others-when-it-waits-for-a-callee-or-an-inline.md),
in ord1's pull request).

**Next:** what's left of #3750 is listed on the issue.
