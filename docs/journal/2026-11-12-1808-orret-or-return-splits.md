# 2026-11-12: `||` early-return splits over the remaining drafts (orret)

**Done.** Took #2052's PlayHornOrSiren fix (an `if (a || b) return;` written as one `if`/`return` per operand) to the
drafts that have such tests. A scan of every game draft's body, compiled or under `#ifdef NONMATCHING`, finds ~59 with
`||`/`&&` early returns, breaks or continues. Free ones tried: 716380 VolumetricCloudsRender, 58a330 DrawRadar,
63e990 CTaskComplexEnterCar::CreateNextSubTask, 7086b0 CastShadowEntityXY, 5f0360 KillPedWithCar, 629920
CTaskSimpleFight::ProcessPed. For each: every `||` early exit split at every subset of its operands (and every
combination of sites), consecutive `if (a) J; if (b) J;` merged into one `||`, `&&` early exits nested (and the `||`
group at their end split), each `return;` dropped, then three greedy rounds of gp3b's gen.py generators on top. For
629920 also every shape of its inlined `GetAvailableComboSet`'s early returns, scored with the callee's own copy.
62e540, 62cce0, 4e50e0 (claimed by another pass), 4e6550, 612f90, 614720 (claimed within 6 hours) and the Camera.cpp
drafts (open #2019) were left.

**Learned.**
- None of the splits, merges or nestings moved any of the six; the #2052 effect needs a shared tail that cl keeps in
  the wrong arm, which none of these has.
- 7086b0 went from 488 to 229 bytes through statement order: in the second of the three cut points that close an
  edge's loop, the list's y is stored before its x (`pToList[n].y = ...; pToList[n++].x = ...;`). gen.py's `swap` found
  it in a form that changed meaning (the `++` moved with the statement); writing the same order without changing
  meaning keeps the gain. Worth doing for any meaning-changing swap that wins.
- 63e990's remaining 68 bytes are an eax/ecx/edx rotation from +0x261; storing m_vTargetDoorPos before m_iTargetDoor
  fixes most of it (54 -> 29 normalised instructions) but the original stores the door first, so it isn't the source.

**Next.** 4e6550 AddSayEvent (its prologue pushes) and 612f90/614720 once their claims are older than 6 hours; the
generators (`orsplit`, `ormerge`, `andnest`) are in `.wt/orret/build/orret/gp/gen.py`.
