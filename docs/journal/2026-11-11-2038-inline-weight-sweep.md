# iw1: an inline-weight sweep over the game drafts

## Done

Compiled all 347 game drafts outside Audio (`try-func --diff`, with NONMATCHING) and counted the calls on each side, then
read the drafts' own comments for inlining. Those whose difference is mainly a call one side inlines (skipping the
rewritten ones, Camera.cpp, Vehicle/Bike/Automobile/Collision.cpp and Events.cpp):

| Draft | Call | Weight | Needs | Result |
|---|---|---|---|---|
| 45e300 `CReplay::RecordThisFrame` | sub_45bf90, sub_45c070 (orig calls) | 52 | >= 74 | matches: two size loops as `while`s (93), #1803 |
| 5da230 `CCustomCarEnvMapPipeline::SetFxEnvTexture` | CPool::Delete (orig calls) | 69 | >= 74 | matches: `(...) == true` (86) and the arms swapped, #1691 |
| 541290 `CPad::ResetAverageWeapon` | GetWeapon(NULL) (orig inlines) | 79 | < 74 | left: GetWeapon's forms that keep its bytes stay at 79-93; testing the L1 flag first gives 75 but changes GetWeapon |
| 5e0820 `CPed::PositionPedOutOfCollision` | operator- (orig calls) | 29 | >= 74 | left: its loop as a `while` gives 76 but also calls SetPosition, GetHeading and SetHeading |
| 738b20 `CProjectileInfo::Update` | GetRandomNumberInRange (orig calls) | 56 | >= 74 | left: the frame and the loop pointer differ as well (gb6) |
| 5d9900 `CustomPipeRenderCB` | D3D9RenderNotLit 57, sub_5daac0 20 (orig calls) | | | not tried: the frame differs too |
| 606ba0 `AddAcquaintanceEvent` | HateBadlyLit's constructor (orig inlines) | 385 | < 74 | not tried: five times over |
| 6ee5a0 `SplitWaterTriangleAlongYLine` | | | | not a weight: all 26 Interpolate sites score 78 (calls, as in the original); the comment is out of date |
| 612cd0 `AddDeadPedInFrontOfCar` | IsSphereVisible's 3-argument form | | | needs Camera.h |
| 453690 `CalcPedRoute` | PossiblyAddThisNode | | | not tried: the layout differs too |

Held by others: 5dd220 loadGrassModelSet (gc7). 40c6b0 ConvertBufferToObject already uses a folded test for its weight.

## Learned

- docs/symptoms/2026-11-11-2038: each `for` written as a `while` ahead of a call multiplies its weight again (52, 63,
  93, 148 for none to three), and the loop round the call doesn't count.
- SetFxEnvTexture: `== true` alone calls Delete but lays the `fxTexture` arms out the other way; with the test inverted
  as well it matches.

## Next

The two-loop `while` lever and `== true` both move every later weight, so check the whole function's inlines in the
logging compiler (scratchpad iw1/lgall.py lists the sites that flip) before comparing bytes.
