# 2026-11-11: three FAKEMATCHes closed by getters with their return in parentheses (fm8g)

**Done:** record.h's `GetSpeedX/Y/Z` and Timer.h's `GetTimeStepInSeconds` and `GetTimeStepInSecondsNonClipped` return
their quotient in parentheses, so Android's calls match in `CVehicleRecording::InterpolateInfoForCar` (#1510),
`CBike::ProcessRiderAnims` (#1136) and `CCamera::ProcessFade` and `ProcessMusicFade` (#1173).

**Learned:** cl keeps an inline's return parentheses when it substitutes the body, so the caller's product isn't
reassociated through them: docs/symptoms/2026-11-11-1435-a-getter-whose-return-is-in-parentheses-isnt-reassociated.md.
None of the 23 other users of the Timer.h getters moved.

**Tried and left:** #1143 (`(ScaleY * 32.0f) * 0.5f` matches too, but it's parentheses for parentheses), #1622 and
#1075, with what was tried in their comments.
