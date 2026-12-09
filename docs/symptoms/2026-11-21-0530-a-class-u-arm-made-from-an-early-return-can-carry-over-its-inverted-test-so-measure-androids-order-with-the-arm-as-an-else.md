# A class U arm made from an early return can carry over its inverted test, so measure Android's order with the arm as an else

Family: flow

**Symptom:** a single return lands with a same-value store as a class U arm
([11-20-1028](2026-11-20-1028-a-result-locals-initialiser-holds-its-register-on-every-path-that-reaches-the-return-without-reassigning-it.md)),
and the arm comes first under a test that is the inverse of Android's. The inversion wasn't measured: it was the old
early return's (`if (x == 0) return NULL;` became `if (x == 0) p = NULL; else {...}`), and the U ruling covers the
store, not the order of the test. `CTaskComplexFollowPatrolRoute::CreateSubTask` (670b00, cnr #3660) had
`if (m_pRoute->GetSize() == 0) p = NULL; else {...}` where Android's text has `if (m_pRoute->GetSize() != 0) {...}`;
cnr had measured only Android's block without an arm (11 bytes off).

**Try:** keep the arm and put it after Android's block as its `else`, then compile that. aud13 (#3669) did, for three
functions where the inverted order had come in this way:

- 670b00: Android's test with the arm as its else gives the same bytes and landed:

  ```cpp
      if (m_pRoute->GetSize() != 0)
      {
          if (m_iProgress == m_pRoute->GetSize())
              m_iProgress--;
          ...
      }
      else
          p = NULL;
      break;
  ```

- `CTaskComplexSequence::CreateNextSubTask` (632c70): Android's `CTask *pNextSubTask = NULL;` initialiser gives the
  same bytes and landed, but Android's `if (iRepeatProgress != m_iRepeatMode)` with the Clone first is 25 bytes off,
  so the `==` order with the NULL arm first stays (an r15c splice is the same either way);
- `CWanted::CanCopJoinPursuit` (562f60): Android's `if (nCopsInPursuit >= nMaxCopsInPursuit) { ... } return true;` is
  6 bytes off at +1b, so ours stays, listed as cl needing it (r15c gives libGTASA's code for both forms).

An order that cl needs and the evidence can't choose is not part of the U ruling's arm, so it needs its own note (or
tag); the arm's note doesn't cover it.
