# FAKEMATCH cleanups, fm11's second batch

Both from docs/symptoms/2026-11-11-1435-a-getter-whose-return-is-in-parentheses-isnt-reassociated.md.

## Done

- #602: TimeCycle.h's GetDirectionalRed, Green and Blue return their product in parentheses, and
  SetLightsWithTimeOfDayColour (7354e0) takes Android's `CMaths::MultNorm(CTimeCycle::GetDirectionalRed(),
  CCoronas::LightsMult)` (without the mobile build's `* 1.5f`). Either MultNorm operand order matches, and so does
  `LightsMult * GetDirectionalRed()`. Their other users, in Ped.cpp and Automobile.cpp, still match.
- #691, its TimeStep local only: `CMaths::Min(1.0f, CTimer::GetTimeStepInSeconds() * 0.5f)` matches now. Android's
  `Min(GetTimeStepInSeconds() * 0.5f, 1.0f)` is 211 bytes off, so Min's operands stay in the order we had.

## Left

- #869: the same idea doesn't reach it, as Android's `(l + r) * 0.5f / 50.0f` has no getter.
