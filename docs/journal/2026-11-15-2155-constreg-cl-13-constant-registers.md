# 2026-11-15: when cl 13 keeps a constant in a register, read from C2.DLL (constreg)

**Done:** read cl 13's C2.DLL (copy in ida/constreg, routines renamed) for the decision between a register and immediates
for a constant: the colour pop loop (1072311b), its weight <= 0 path (1072a5b1 and the preferred-register force at
1072a755), the use and def costs (10725753, 107257b6), and a pass after colouring that wasn't known: the scratch
register pass (1075a204) scores each callee-saved register (1075cfe9 sets the scores, 1075d105 adds them) and 1075dda3
gives back the cheap ones (10778945 rewrites the uses as immediates and deletes the loads). Checked with a logging hook
(ida/constreg/kit/relhook.py: `release reg= score=` per register and `cval id= value= weight=` before each constant's
node) on eight tiny cases (build/cr/t in the worktree, copied to the kit): every logged score was the predicted one,
and the code followed the `<= 2` line in all of them.

**Learned:**
- It is VC6's rule (#2677): a constant's weight is its memory-operand uses less its loads, times the loop factor; at
  its turn it's coloured only with weight > 0, or at weight 0 when its preferred register is free.
- A dropped constant is split like a variable, not turned into immediates at once (11-14-1114 said otherwise).
- New: a callee-saved register holding only constants is given back unless their score is 3 or more; that is the
  "weight >= 3 to keep a register of its own" seen in #2451's tiny cases. It's per register, so two constants sharing
  one add up, and a register that also holds a variable is never given back (symptom 2145).
- CamControl (527fa0): every constant is dropped in the first pass. The original's `mov ebp, 12h; mov ebx, 2;
  mov edi, 6` are three split pieces; ours cuts the same uses into other pieces (2's near the start has weight -4, 3's
  reaches from the start to the ped zoom block and takes edi by preference, 0x12's has weight 0 and no preference).
  No source form found; the four stubs stay waiting.
- Other drafts: AEFrontendAudioEntity::AddAudioEvent's three weight-1 zero pieces in ebx score 3 and keep it, so its
  gap is the zero's first-pass drop (prio), not the give-back. 4e6550 and 63e990 are already matched.

**Next:** the split's piece boundaries for constants (VC6's are in ida/vc6spill; cl 13's 1074d99c family is unread) are
what CamControl needs: why our 3's first piece reaches the ped zoom block and the original's doesn't.
