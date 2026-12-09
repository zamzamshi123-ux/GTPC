# 2026-11-09: CDarkel::DrawMessages as a draft (#35)

**Done:** `CDarkel::DrawMessages` (43cec0) is written and recorded as a draft, three bytes off. PC's differs from
Android's: no touch widget, but the timer and kill count drawn at the right edge at `GetYPosBasedOnHealth` heights, as
`CHud::DrawMissionTimers` does, and nothing for the failed state. Its switch needs `case 3: return;` to get the
original's four-entry jump table (as `docs/decompiling.md` says for a slot that goes to the end), the start message's
time is worked out in each arm rather than before the test, and the kill count clamp is `KillsNeeded >= 0 ? KillsNeeded :
0` (`setl`), not Android's `> 0` (`setle`).

**Learned:** the one difference left is an `faddp` scheduled against a `push ecx`, and an unrelated `SetScale` argument
moves it (`docs/symptoms/2026-11-09-1309-an-unrelated-float-argument-moves-an-faddp.md`).

**Left:** the draft, and `sub_43E020`, `sub_43E050`, `sub_43E080` and `sub_43e090`, untouched.
