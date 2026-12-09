# 2026-11-21: #3750 (ord1) definitions in the original's emission order, the files that come out whole

**Done:** moved function definitions (whole, with the comments right above them, nothing else changed) in the 40 files
whose functions now come out of cl in exactly the original's address order: 71 functions that were out of place there
are in place. `link7.py --compare` on this branch: objects whose own functions come out in another order than the
original's 191 of 470 before, 1,660 of 11,819 functions out of place; the after counts are in the pull request. No byte
of the build changed (ld places every function by address); every gate passed.

**Learned:** definition order isn't emission order: cl 13 holds back a function that calls one of the file's functions
not compiled yet, or uses a header inline that isn't ready, and emits those after the rest in passes
([symptom](../symptoms/2026-11-21-2244-cl-13-emits-a-function-after-the-files-others-when-it-waits-for-a-callee-or-an-inline.md)).
So the order kept for each file is the one the compile showed to come out closest to the addresses, from two tries:
plain address order, and an order chosen with a model of that hold-back fitted to the file's object. Each was kept only
if `try-func.py SOURCE` still matched every function.

**Next:** the other files in batches (ord2 to ord4); what no order fixes is a header or inline-copy difference
(docs/decompiling.md#linking-with-link-70, kind 2).
