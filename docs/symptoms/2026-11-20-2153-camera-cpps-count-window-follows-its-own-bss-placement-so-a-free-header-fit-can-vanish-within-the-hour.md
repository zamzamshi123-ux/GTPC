# Camera.cpp's count window follows its own .bss placement, so a free header fit can vanish within the hour

Family: tools

**Symptom:** a backed header move fitted every count-fragile unit's window when you measured it, with no payment, and an
hour later try-func shows Camera.cpp's 518500 differing on current main, although nothing you touched changed.

**Try:** check what landed in Camera.cpp's data placement since you measured, and measure the windows again. pay7 (no
PR) measured four blocked moves on main 50150e53f: World.h's `GetMovingEntityPtrList` (+1 symbol), door.h's `RetAxes`
and Vehicle.h's `GetVehicleUpgradeArray` (+2 each) each fitted alone, and the three together kept all 13 fragile units
with no payment at all. Then #3617 (dat9, merged 18:33Z) put Camera.cpp's .bss in the original's order, which moved
Camera's count keys ("BUSTED" at 0, gHCM at 17), and the window of a top-of-file shift for all four Camera functions
went from 0..+10 (since crJ,
[11-20-1313](2026-11-20-1313-an-unused-local-moves-a-later-functions-bytes-through-a-key-its-file-declares-after-it.md))
to 56..63 and 0, room -8..0. On 4f0d39bad each move needs +54..63 more in Camera, the next turn of the period of 64
([11-20-1317](2026-11-20-1317-under-the-real-precompiled-header-camera-cpp-is-the-binding-count-fragile-unit-and-a-header-move-it-reads-costs-about-57.md)),
with about 35 payable DWARF-only declarations left outside the precompiled header. The fourth, WeaponInfo.h's
`GetAnim2FireTime`, also breaks ControllerConfig's 52fe10 (+2 against room 0..+1). So before landing a header move that
Camera.cpp reads ahead of its keys, look for open data-placement PRs on Camera.cpp; a fit measured on main is only good
until the next one lands
([11-20-1052](2026-11-20-1052-re-measure-a-blocked-payments-cost-on-current-main-before-paying-it.md)). pay7's table on
4f0d39bad: Camera 56..63, 0; PedGroup 63, 0..4; Stats -5..0; ControllerConfig 0..+1; the rest wide
(`enum/pay7/windows-main-4f0d39bad.txt`).

**Again (lev, #3652):** door.h's `CDoor::RetAxes` in its class (its DWARF declaration, door.h:130) built `matches` on
main 2abe17a76 with the tag's Automobile.cpp body gone. After the merge of 9785fd46f (datA's #3640 carctrl.cpp payment
and dat11's #3643 Stats.cpp `.bss`), the same move was 12 bytes off at ProcessArrestCamOne (518500), Camera.cpp's
window again, so the body stayed in Automobile.cpp with #2103's tag. Measure a header move on the exact merge base it
will land on, after the data placements queued ahead of it.
