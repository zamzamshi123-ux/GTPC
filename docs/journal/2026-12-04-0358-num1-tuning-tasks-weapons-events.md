# 2026-12-04: (num1) the tasks', weapons' and events' tuning literals explained (#4452)

Part of the leftover pass on #4452, as the vehicles' and Core's PRs did: one comment per tuning-heavy file, before its
first function, saying its bare float literals are tuning and arithmetic with no name known, and how many of their
values Android's file of the same name also has as literals.

## Done

Tasks' TaskAttack, TaskJumpFall, TaskBasic, TaskCarAccessories, TaskGangs, TaskGoTo, TaskInterior, TaskPartner,
TaskPlayer and TaskSecondary; Weapons' Weapon, WeaponEffects, Explosion and ProjectileInfo; Event's Events and
EventHandler. Comments only (EventHandler.cpp's 4c2610 keeps its count: a comment is no symbol).

## Learned

- Android's files have 94-100% of these files' float values (WeaponEffects.cpp 60 of 64; the rest all of them), and
  name none of them.

## Next

- The renderer's, objects' and the remaining smaller files, in their own PR.
