# Walking pointers are marked by the liveness run before the second pairing; only pairing-made ones stay unmarked

Family: loops

**Symptom:** as in [11-17-1405](2026-11-17-1405-the-walking-pointer-pair-flag-is-the-latch-copys-last-use-mark.md):
the original walks two or three pointers with one stride temporary, where ours merges every counter-derived pointer
into one, because every candidate's latch copy `S = t` carries the last-use mark that lets the pair merge.

**Where the mark comes from (C2 13.00.9466, checked with hooks):** cl optimises each loop in a fixed order: a first
pairing pass, the unroller, a liveness run (C2 107441F5 calling 1070b105), a late candidate pass (10744601) and the
second pairing pass, which is the one that decides the pairs. The pointers' latch steps (`t = S + stride; S = t`) are
made inside the unroller, so the liveness run before the second pairing does visit them, and it marks the copy's source
as t's last use whenever t isn't live after the copy. It never is: the tuples after a latch copy read the pointer S
itself (the next step, the loop test, a copy into a user variable), never the temporary t. That holds for every form
tried: the step at the top or in the `for`, the pointers reassigned in the `for`'s step from the stepped counter, the
stepped pointer read after the increment, a pointer loop test, a pointer used after the loop. Hooking all sixteen
other places in C2 that can set the mark shows none of them touches these operands; correcting 11-17-1405, the copies
aren't made after the liveness walk.

**Which candidates come out unmarked:** only induction variables made after that liveness run. In a survey of eight
large game files, every unmarked candidate was one the second pairing made itself: when two candidates with the same
stride have DIFFERENT bases (`X[i]` and `Y[i]` in two global arrays), the pair isn't rewritten one from the other but
both from a new shared index variable, and that new one's latch copy has no mark. It then keeps apart from any other
unmarked candidate and takes in the marked ones. Candidates that share a base (fields of one array of structs, as all
of 5dad00's pointers into `triPlants[TriIdx]` do) are rewritten from each other by their constant difference and
never make a new one.

**Try:** for 5dad00, a form where the three pointers V1, V2 and V3 reach the second pairing as candidates made after
that liveness run: either through the shared-index path (two same-stride candidates on different bases), or through
the late candidate pass (10744601, whose maker 10798f4e runs twice in this file but not for the tiny cases tried).
Also seen in the tiny cases: a counter that is itself the index of a byte array (`D[i]`) keeps counting up and
compares against a limit read again from memory, as the original's TriIdx does. Kit:
`~/.cache/gtasa-pc/helpers/dad7/` (orhook.py hooks the sixteen mark sites; luhook.py logs the liveness use mark for
given operand addresses; enthook.py logs entries to the loop passes; ivhook3.py adds the latch tuples after each
candidate's copy with their flags and the tuple byte at +23; hs.py summarises variants; build/tiny/lc.sh in the
worktree for tiny cases).
