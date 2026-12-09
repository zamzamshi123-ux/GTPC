# 2026-11-13: FAKEMATCH retries with the logging compiler (fml2, list B)

**Done.** Each tagged form was logged with and without its workaround (`logging-cl.py ... /d2Fg`), and the two logs
were diffed for the function, to find which decision the workaround flips:

| issue | function | decision | outcome |
| --- | --- | --- | --- |
| #1678 | `CWaterLevel::SetUpWaterFog` 6ea9f0 | scheduler (a `#615` node's latency) and commute (the flag sum's symbol numbers) | `case3` cleared first (pinned by the sum's order), bracketed fog top; local gone |
| #1883 | `CStuckCarCheck::AttemptToWarpVehicle` 463a60 | block order (`order il` = source order, the inlined test's return merged into the last one) | the turned test is the original's form; tag dropped |
| #765 | `CWeather::Update` 72b850 | block order (if/else arms keep source order; the threaded tests only retarget) | the 0.0f-first arms are the original's; tags dropped |
| #1746 | `CTaskSimpleWaitUntilAreaCodesMatch::ProcessPed` 635640 | cross-jump (`merge tail` keeps the first `return true` only with the `else`) | the original's form; tag dropped |
| #962 | `CWeapon::CWeapon(eWeaponType, int32)` 73b430 | none: the asm executes both stores (#2097's rule) | tag dropped, also #804's leftover in `Initialise` |
| #1227 | `CAutomobile::HydraulicControl` 6a07a0 | commute: the four loops' member reads are pointer temporaries ordered by number mod 4 | the local becomes a bracketed product (same paren node) |
| #1985 | `CAutomobile::ProcessSuspension` 6afb10 | commute: tv numbers mod 4, shifted by the header DotProduct's paren | needs -1 or +2/+3 paren nodes; open |
| #1790 | `CEntitySeekPosCalculatorXYOffset::ComputeEntitySeekPos` 6946a0 | commute: FromAdd's reference temporaries mod 8 | needs one first-pool symbol fewer (or 7 more); open |
| #1153 | `CPhysical::ApplyCollision(CEntity *)` 5435c0 | commute: DotProduct's reference temporaries mod 8 | needs 3 more symbols mod 8; getters and direct reads don't do it; open |
| #1328 | `CCarCtrl::FindPercDependingOnDistToLink` 422620 | commute: the two GetPosition() temporaries | open |
| #1622 | `CHud::DrawPlayerInfo` 58eaf0 | commute: the doubled paren makes the product a bigger operand | open |
| #1212 | `CAnimBlendAssocGroup::CreateAssociations` 4ce220 | register of a block-local range (not in `colour`); the copies are merged by a later `merge sunk` | open |

**Learned.** A named float local and a bracket are the same `paren` in the IL, so a FAKEMATCH float local can become
a bracket (or the other way round) with the same code, and a `paren`'s `#615` node takes over the latency of the
instruction it follows (symptom file of this time). Block order follows the source, so an arm the original lays out
first was written first.

**Helpers** (in `build/fml2/` of the worktree): `lc.sh` (logging compile), `fx.py` (one function's log lines), `lv.py`
(log each source variant), `tv.py` (try-func each variant; both take a `REGION`).
