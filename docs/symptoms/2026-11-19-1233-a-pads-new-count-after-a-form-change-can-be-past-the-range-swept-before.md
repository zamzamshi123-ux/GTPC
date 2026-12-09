# A pad's new count after a form change can be past the range swept before

Family: locals

**Symptom:** an invented form next to a tagged numbering pad is replaced by the backed one, and the pad, swept over
the range that worked before, differs at every count, so the backed form looks unreachable.

**Try:** sweep the pad to its current count plus 8 or more after each form change, not only the old range (the
retune itself is [11-19-0611](2026-11-19-0611-a-tagged-pad-can-be-retuned-to-let-a-backed-form-in.md)).
`CVehicle::FlyingControl` (6d85f0, #3429): the invented `fLimit` local (#2881) went for Android's form, the product
at both uses, as libGTASA's DWARF has only the static:

```cpp
if (fFormLift * fForwardSpdSqr > LIMIT_RC_PLANE_FORM_LIFT * 0.008f)
    fFormLift = LIMIT_RC_PLANE_FORM_LIFT * 0.008f / fForwardSpdSqr;
```

It matches with the dead `if (bDebug)` statement at 9 to 16 products (`m_vecMoveSpeed.x * 5.0f` to `* 8.0f` added);
none and 1 to 8 differ (6 bytes at +1427 or 24 at +163). jnt's sweep, which found 5 to 8 with the earlier form,
stopped at 8. In the same pass `CReplay::PlayBackThisFrameInterpolation`'s probe (45f380, #2781) went from 35 to 34
terms: 34 to 39 match, none and 3 to 33 differ by 24 to 27 bytes, 40 to 43 by 14.
