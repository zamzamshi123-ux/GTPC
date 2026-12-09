# A tagged pad can be retuned to let a backed form in

Family: locals

**Symptom:** a function carries an invented form that libGTASA's text contradicts and a tagged numbering pad (unused
ints, a dead statement), and the backed form, tried with the pad at its current count, differs, so the invented form
looks needed.

**Try:** sweep the pad again with the backed form in, not only at its current count (#3397):

- `CBike::ProcessControl` (6b9250): libGTASA's line table has `CVector vecOrigMoveSpeed = m_vecMoveSpeed;` on one
  line, where #2443 split it into a declaration and an assignment. With the one line the function matches with #2345's
  unused ints at 8 (`int32 nUnused7 = 0;` added; it was 7); 0-7 and 9-14 differ.
- `CVehicle::FlyingControl` (6d85f0): libGTASA's 3847 has no bracket round the Min call, which #2881 had added. With
  `fAngleOfAttack = CMaths::ASin(CMaths::Max(-1.0f, CMaths::Min(1.0f, fAngleOfAttack)));` it matches with the dead
  `if (bDebug)` statement at five products (`m_vecMoveSpeed.x * 4.0f` added; it was four); 5-8 match, 0-4 differ.

The pad stays one tagged part, at its new count, and the invented form goes. Counts can repeat: with the unbracketed
propeller form, `CPlane::PreRender`'s pad gave the same bytes at 10 and 18 ints, period 8, across 0-24 (jnt's notes give
period 4 for `UpdateCarAI`'s probes), so one period of counts is the whole sweep there.
