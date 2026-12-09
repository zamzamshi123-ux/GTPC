# libGTASA's jump table for a small switch is a compare chain on PC that cl won't give from a switch

Family: flow

**Symptom:** libGTASA's rows show a `switch` (a `tbb` jump table on the switch line, the cases on the lines after
it), PC's code is a short `test`/`cmp` chain, and ours is an if/else chain. Android's `switch` text looks backed by the
rows.

**Try:** keep the chain. A switch of two to four cases on PC isn't the same switch under cl 13: it gives a jump table
for four cases on an `int8`, and another chain for two cases and a default. mac (#3599), each measured with a
whole-file try-func and listed as cl-needs-ours on #3403:

- `CWeaponInfo::GetWeaponInfo` (743c60): libGTASA's tbb on 128, cases on 129-135. Android's `switch (nSkillLevel)` is
  73 bytes off from +0, as cl makes a jump table where PC has `test cl, cl; jne`. Ours stays:

  ```cpp
  if (nSkillLevel == WEAPONSKILL_POOR)
      WeaponTypeSlot = WeaponType + WEAPONTYPE_LAST_WEAPONTYPE - WEAPONTYPE_PISTOL;
  else if (nSkillLevel == WEAPONSKILL_STD)
      WeaponTypeSlot = WeaponType;
  else if ...
  ```

- `CClothes::RequestMotionGroupAnims` (5a8120): `switch (grpId)` (505:5, two cases and a default) is 64 bytes off from
  +20.

A large sparse switch does the same the other way
([11-16-0428](2026-11-16-0428-a-compare-chain-in-case-order-is-an-if-else-chain-where-android-has-a-switch.md)). A
one-case switch is different: cl keeps it as written
([11-20-1528](2026-11-20-1528-a-one-case-switch-that-returns-is-if-x-ne-k-return-b-return-a-under-cl.md)).

Why no switch spelling gets there, and how to tell from PC's bytes alone, with `GetHitLevel` (5bd360) as a third
case: [11-21-0448](2026-11-21-0448-a-switch-compares-in-ascending-order-before-any-case-body-so-an-interleaved-or-unsorted-chain-is-an-if-chain.md).
