# 2026-12-04: the health triangle over a recruitable ped points down (GTA_FIXES, from SilentPatch, spF, #5007)

**Done.** SilentPatch's "the health triangle displaying when aiming at peds is now properly orientated (it's now upside
down) for peds the player can recruit" (SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten as
plain source under `GTA_FIXES` in `CPlayerPed::DrawTriangleForMouseRecruitPed` (PlayerPed.cpp).

**Cause, in our source.** `DrawTriangleForMouseRecruitPed` draws a health-coloured triangle over the ped the mouse
locks on to (`m_pMouseLockOnRecruitPed`). For `PEDTYPE_GANG1` its tip is at the bottom (upside down), for every other
ped at the top. The recruiting code in the same file (`ProcessGroupBehaviour`, `MakeThisPedJoinOurGroup`) takes
`PEDTYPE_GANG2`, Grove Street, CJ's gang; `PEDTYPE_GANG1` is the Ballas. So the marker for recruitable peds went to the Ballas. SilentPatch changes the compare's
byte from 7 to 8 (`60BC52`, the 1.0 US exe's).

**The change.** Under `#if defined(GTA_FIXES)` the test is for `PEDTYPE_GANG2`; the original is in the `#else`.

**Next.** #5007's list.
