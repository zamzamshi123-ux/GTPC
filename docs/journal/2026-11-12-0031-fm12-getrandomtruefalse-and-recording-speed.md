# 2026-11-12: GetRandomTrueFalse as a ternary, the recording speed as Android's (fm12)

**Done**
- #1084: `CCarCtrl::SteerAICarWithPhysicsFollowPreRecordedPath` (432dd0) matches with Android's recording-speed
  expression now that record.h's getters return their quotient in parentheses (#1681); the two locals and the tag went.
- #1261, its GetRandomTrueFalse half: General.h's `CGeneral::GetRandomTrueFalse` returns `... < RAND_MAX / 2 ? true :
  false`, which every caller in the build matches with, and which lets `CFireManager::Update` (53af00) call it as Android
  does. Its DotProduct half (the written-out sum, z first) stays tagged.

**Learned**
- A bool inline's body form decides both how its callers use the result and how much it weighs in cl's inliner
  (docs/symptoms/2026-11-11-2347, updated): the ternary keeps the call sites that fold it into a `?:` and inlines Fire's.

**Left**
- #544 and #1793 still need their locals: no body form fixes them without breaking the ternaries in
  ChoosePoliceCarModel and SetupHousePeds.
- #1328, #1696 (locals count), #1028 (negation, matches only with redundant brackets), #1730 (matches only as a ternary
  with both arms cast to int16): commented, not changed.
