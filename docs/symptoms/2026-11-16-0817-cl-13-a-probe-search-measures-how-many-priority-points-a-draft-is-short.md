# cl 13: a greedy probe search measures where and by how much a draft's colouring is short

Family: locals

**Symptom:** a game draft whose code is the original's but for its colouring, with a known requirement ("pPed must be
coloured after tv1007") and no form found that meets it.

**What was found:** asm22's VC6 search (2026-11-16-0731) ported to cl 13: copies of the function renamed `NAME_vK`, 24 per
compile (member copies declared in a mirror of src/ with the class's declaration line copied, `virtual` dropped),
each with one more probe: `VRead(x)` (an inline template reading `*(volatile T *)&x`), `KeepIt(x)`, or a dead
`VRead(x);` after a statement, for each use of the listed locals, members and `a->b` reads. Scored as rank-drafts.py
scores (the masked sequence diff, then try-func's differing bytes); identical code is counted once. A round on a 2,000-line
file takes about 4 minutes.

On `CTaskSimpleFight::ProcessPed` (629920) with currentCombo declared ahead of the chainsaw test (97 masked), one
volatile read of pPed in the idle arm's `GetMoveState()` test gave 2 masked: only that load differs from the original.
The colour log puts pPed at 38 from 44, tied with tv1007 (38, higher order), which is x62's requirement met exactly. The
original keeps that reference (pPed is in ebx there), so the probe doesn't show the original's form. It gives the
size of the gap (6 points, one reference's worth in that block) and shows that nothing else in the function is wrong.
None of the block's own forms (Android's `< PEDMOVE_JOG`, IsPlayer first, the member, a nested test, one
`m_pIdleAnim == NULL` round the chain) gives those 6 points.

On 4dfe30 (beam of 6), 60dc50, 4caae0 and 4c8e60 the search found nothing that locates a lever. On 4c8e60 three
volatile reads cut the sequence diff from 40 to 22 lines but doubled the bytes, and every hunk of the requirement
stayed.

**Try:** run the search on a draft whose register-masked count (`rank-drafts.py --registers --stack`) is small. Read a
big drop as a measurement: diff the probe's code against the exe, and read the colour log (`node` lines) with and
without it. If the probe's read is one the original has in a register, the probe has only shown how many points are
missing. The scripts are in the session scratchpad (asm24/vs13.py, with spec files s<addr>.py); they're not tools/.
