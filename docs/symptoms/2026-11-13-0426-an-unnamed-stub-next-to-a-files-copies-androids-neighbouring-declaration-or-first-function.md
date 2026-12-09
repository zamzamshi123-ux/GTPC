# An unnamed stub next to a file's inline copies: Android's neighbouring declaration, or the file's first function

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.

Family: calls

**Symptom:** a stub with no caller and no name in a file's run of inline copies (the out-of-line copies cl emits ahead of
the file's own functions), which no inline the draft uses accounts for.

**Try:** two things that named three of them.

- Look at what Android's header declares next to the copies on either side, bodies or not. TaskPolice.cpp's 68b5a0
  (`mov eax, [ecx + 0Ch]` / `ret`) sits after `CTaskComplexPolicePursuit::CouldJoinPursuit`'s copy: the next inline in
  Android's TaskPolice.h is `CTaskComplexKillCriminal::GetCriminal()`, which our header lacked (`m_pCriminal` is at 0xc),
  and `CreateSubTask` reading `pPartnersTask->GetCriminal() == m_pCriminal` for Android's `pPartnersTask->m_pCriminal`
  emits it there, the file's other functions unchanged. PedGeometryAnalyser.cpp's 5f1360 (`mov eax, 10h` / `ret`) sits
  after `CPedIntelligence::GetNearbyVehicles`'s: Android declares `int GetMaxNumVehiclesInRange() const;` on the next
  line, with no body, as nothing there calls it out of line, and `ComputeClearTarget`'s `const int N = 16;` right after
  its `GetNearbyVehicles()` is where it's used (a pull request of its own: the header's new line flips PedGroup.cpp's
  pad).
- The stub after the last copy needn't be a copy: 5f13e0, a bare `ret` right ahead of `ComputePedShotSide`, is Android's
  `void ResetDebugPedAICounters() {}`, defined at the top of PedGeometryAnalyser.cpp ahead of `ComputePedShotSide` there
  too. Read what Android's file defines before its first function, not only its headers.

The copies aren't in the order the file uses them (PedGeometryAnalyser.cpp's run has `CVector::FromMultiply` first, used
at line 80, then `GetNearbyVehicles`, used last), so a stub's place says which copies are its neighbours and not where
in the file its use is.
