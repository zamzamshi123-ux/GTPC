# 2026-11-07: carctrl.cpp's plane, heli and boat AI (#27, part 2)

**Done:** on top of #966 (part 1), 32 functions of carctrl.cpp: the plane AI (`FlyAIPlaneInCertainDirection`, its
flight height helpers, the dog fight, the guns and the steering wrappers), the heli AI (`FlyAIHeliToTarget_FixedOrientation`,
`FlyAIHeliInCertainDirection`, the steering wrappers, `FireHeliRocketsAtTarget`), the three boat steering functions,
`TestForThisAngle`, `ClipTargetOrientationToLink`, `SteerAICarBlockingPlayerForwardAndBack` and the vehicle pool's
`GetIndex`. 26 match (one FAKEMATCH, #1028), 6 are drafts. The placeholders took Android's names by their callers and by
the order of Android's file (FindPercDependingOnDistToLink, FindIntersection2Lines, ClipTargetOrientationToLink).

**Learned:** the PC code differs from Android's in small ways the asm shows (symptoms files of this time): vector sums
work out their right operand first, the heli throttle is cleared and added to in each arm, clamps written with the
constant first, `CMaths::Clamp` for the boat's steering, switches on one case (`movsx; dec; je`) where Android has an
`if`, and a 2D magnitude of the whole move speed where Android builds a flattened vector. Four of the six drafts are
x87 register or operand-order choices around the vehicle's matrix rows (`CMatrix`'s rows are cast pointers here), and
one is the protection's rewrite of `GetIndex`'s addressing.

**Decided:** no `CMatrix` change to try the row-pointer theory, as every file uses it; the drafts say what differs.

**Next:** the rest of #27 is free: GenerateCarCreationCoors2, ChooseModel, PossiblyRemoveVehicle, the weaving and
slowing-down helpers, the PickNextNode drivers and the SteerAICar* drivers.
