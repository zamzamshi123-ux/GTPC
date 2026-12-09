# Game drafts, pass 3 (c): statement-level batch variants

Twenty close cl 13 game drafts (odd ranks 61-119 of the 40-1500 byte list, less those gp3a/gp3b held and one claimed
for a dual match), each run through statement-level variants batch-compiled in one try-func compile (gp3b's `bt.py` /
`gen.py` generators: sink/hoist, return vs break, tail-merge in/out, else wrap/unwrap, arm flips, swaps, `T x; x = e;`,
lone-call brackets, valued-locals probes) and hand-written combination sweeps, scored by nd.py's normalised count.

Matched: `CAEStaticChannel::Play` (4f0bd0) with Android's statement order (`m_bShouldPlay = true;` after the paused
flag) and the bool written as an if/else; `CTaskComplexFollowPointRoute::GetNextWaypoint` (669420) with a `>=` test
and the zero vector returned from the switch's default (symptom 2026-11-12-1410). Closer: `GetNextFileOnCd` (index
stepped in place, 32 -> 28) and `CTaskComplexKillPedOnFootArmed::ControlSubTask` (early `return NULL` plus the roll
timer's test turned round, 134 -> 107, only the pair works). Every other draft's comment now lists what was tried.

The generators win where the fix is a pair of statement changes (KillPedOnFootArmed, GetNextWaypoint); the
register-allocation and frame drafts (PointLights' slots, GetSlot's jump threading, PreprocessHierarchy) didn't move.

Tools in `/home/owner/.cache/gtasa-pc/helpers/gp3c/`: `vb.py` (hand-written variants of one draft, combinations,
helper preludes, batch-compiled), `g.py` (gp3b's gen.py with `infr.py`, which gives a class defined in the .cpp itself
the friend lines the batch's derived structs need), `q.sh` (generators over a list), `base.py`, `notes2src.py`.
