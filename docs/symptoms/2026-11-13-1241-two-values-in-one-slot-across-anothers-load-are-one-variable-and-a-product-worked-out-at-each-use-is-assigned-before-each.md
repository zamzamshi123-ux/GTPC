# Two values in one slot across another variable's load are one variable, and a product worked out at each use is assigned before each

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a draft whose instructions are nearly the original's has four constants' slots and half a dozen floats'
in other places, and no declaration order moves them. `CCam::Process_M16_1stPerson` (5105c0): HeightToNose and
DistBack at esp+20h and +1Ch for +14h and +18h; fSoftMoveRate in a slot of its own where the original keeps it in the
first argument's; fCentreBeta in the argument's slot where the original gives it a new one.

**Try:** list what the original keeps in each slot (every `[esp + n]` in the diff's right column, minding pushes),
then ask `tools/frame-model.py whatif` which reference counts give that. Here only fSoftMoveRate ahead of fCentreBeta
in the list does (`24:3`), and as Android writes it the rate has 3 references to fCentreBeta's 5. The asm says why:
`fstp [esp+60h]` (rate), later `fld [esp+60h] / fmul st(1) / fstp [esp+60h]` (the step, rate times the difference):
the step is stored back into the rate's slot, with fCentreBeta loaded in between, so the two can't be two variables
packed together after it. Written as one (`fSoftMoveRate *= CMaths::Abs(fTargetDiff);` and the rest of the arm on
fSoftMoveRate, where Android assigns fSoftLimitAngle) the variable has the references, takes the argument's slot
first, fCentreBeta is refused it, and all six 4-byte slots are the original's (107 differing instructions to 21).

Two more from the same function:
- The original works `ms_fTimeStep * MULT` out again at each of two later uses (`fld; fmul; fmul [esp+60h]`), where
  the draft stored it once and multiplied from the slot. cl forwards a float local's value to its use when the
  assignment has one use; Android assigns the rate once ahead of both. Assigned again ahead of the second use, both are
  forwarded. A store through `this` lies between the two uses, so cl couldn't have forwarded one assignment to both.
  A forwarded pair has no references in the frame's list, which is how the rate's count is 3 either way.
- `a = b = x;` reads `b` back for `a`: `MaxRotationUp = MaxRotationDown = limit;` stores Down first and counts two
  references for it. The original stores Up first (`mov [Up], ecx / mov [Down], edx`), so it's
  `MaxRotationDown = MaxRotationUp = limit;`, and that order of the two slots follows from the counts. Stores the
  original has between a call's pushes and the call belong to a statement ahead of the call.
