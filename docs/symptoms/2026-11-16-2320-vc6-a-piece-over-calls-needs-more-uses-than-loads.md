# VC6: a piece that runs over calls needs more uses than loads

Family: locals

**Symptom:** the original keeps a pointer in a scratch register (eax) across a run of short `if (x) print(...)` blocks,
reloading it right after each call (`call ...; add esi, eax; mov eax, [esp+4Ch]`), and tests the flags in between with
another register (`mov ecx, [esp+18h]; test ecx, ecx`). Ours has the same statements but no reloads: it loads the
pointer into some scratch register at each use, so the scratch picks after it are one out, and two later arms that
the original keeps apart can end up identical and cross-jumped into one call.

**Why:** in VC6's second round the pointer's piece over that run has weight 2 per use less 2 per load, and the entry
load and each call's reload count as loads. With three uses (one test before the run, two after it) and four loads it
is -2, so at its turn it gets no register, is put in memory and split at its loads (`npw`, then `lsplit` in vc6spill's
sphook log). It needs weight 1 or more. A reference placed after a call in the call's own block adds nothing (that is
where the reload goes); one in a block without a call (a flag test, the switch head) adds 2.

**Try:** count the piece's uses and loads in the colour log (sphook installed; the piece's blocks show as `uses ...
refs=2` for a use and `refs=0` for a reload point). Then look for source that references the pointer in the run's
call-free blocks without making code. Volatile-read probes in those blocks (not keepable, they make a load) confirm
where the weight has to come from. In `_rpD3D9GenerateVertexShader` (75f0b0) two probes, before the useNormals and
useTangents tests, gave weight 2 and the exe's registers for the run; a single probe at the switch head fixed the
arms and the rest of the function's scratch rotor. Extra switch arms with the same body add weight too, but VC6 keeps
them as separate code, so they aren't the original's form.
