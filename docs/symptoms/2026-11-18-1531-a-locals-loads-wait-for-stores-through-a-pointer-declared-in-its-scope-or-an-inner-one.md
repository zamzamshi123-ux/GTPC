# A local's loads wait for stores through a pointer declared in its scope or an inner one

Family: order

**Symptom:** as in 2026-11-16-2024: a stack local's load issues after a global's where the original has it first,
and in the logging compiler's `sched node` lines the local's load lacks the later stores through a pointer as
successors.

**Try:** declare the local in the same scope as the pointer, or an outer one. 2026-11-16-2024 said function scope;
the measure is the pointer's scope instead. In `sub_45d060` (45d060, replay.cpp), with the whole body inside one
extra block (Right, pFrame and pMatrix all declared in it), mode 2's Right.z still loads ahead of
m_cameraMatrix.tx and the function matches. Right in a block round the switch only (pMatrix outside it), in the
switch body (the last case without braces) or in case 2's block is 5 bytes off. That also explains
ProcessLookAroundCam's CamPos, which is block-scope but declared in pMatrix's block, after it, and has the edges.
A block-local copy of the pointer (`RwMatrix *pM = pMatrix;` beside Right, the stores through pM) didn't give them,
probably because the copy is propagated back to pMatrix. So when such an edge is missing, compare the local's
scope with the pointer's, not with the function's (fm-2895, 2026-11-18).
