# Reordering plain local declarations is byte-neutral under cl 13, so declare where the DWARF does and leave the assignment in place

Family: locals

**Symptom:** libGTASA's DWARF declares a function's locals in another order than ours (`decl_line`s in a different
sequence within one scope), or declares one earlier than our first assignment to it, and cl 13's bytes don't seem
to depend on either.

**Try:** move the declarations to the DWARF's order and lines, and keep each assignment where it was. scp (#3746)
swept the scopes of 8541 functions with an r15c splice and moved declarations in 57 functions in 36 files with the
same bytes: AEVehicleAudioEntity.cpp (nine, such as `DemandBankSlot` 4f4e60's `i`, `FreeSlot`, `MinUsers`,
`MinUsersSlot` on 1300-1303), train.cpp (seven), zones, script4, Placeable, Vehicle, fx, and others. Under cl 13 the
order of plain declarations in one scope is free, as their slots follow sizes and lifetimes, not declarations
([11-13-0628](2026-11-13-0628-stack-slots-are-packed-by-size-references-and-lifetimes-not-declarations.md)). Two
kinds of move aren't free:

- **An initialiser that the move takes along.** `CAEVehicleAudioEntity::UpdateVehicleEngineSound` (4f56d0) has `pS`
  on 3950 before `Volume` on 3951, but both are initialised, and swapping them is 12 bytes off at +9;
  `ProcessReverseGear` (4f8df0, `Frequency` 5310 before `Volume` 5311) is 6 bytes off at +1c. Both stay in our order
  (AEVehicleAudioEntity.cpp:1177-1178, 2939-2940 (at 6963fb736)), cl-needs-ours. FindWeaponLockOnTarget's `pTargetEntity`
  ([11-20-1709](2026-11-20-1709-a-pointer-declared-at-the-dwarfs-later-line-instead-of-the-top-took-another-frame-slot-in-findweaponlockontarget.md))
  was this kind too: the move took a `= NULL` store with it.
- **A constant initialiser moved up to an earlier declaration.** `CWaterCannon::Render` (728da0) has
  `bOffsetCalculated` with the top block (169). `bool bOffsetCalculated = false;` there is 2 bytes off at +23; a
  plain `bool bOffsetCalculated;` at the top with `bOffsetCalculated = false;` left where it was matches
  (watercannon.cpp:109, 130). The same goes for an address-taken local's initialiser across a call
  ([11-20-1028](2026-11-20-1028-an-address-taken-locals-initialiser-stays-on-its-side-of-a-call.md)).

So where the DWARF's declaration line is earlier than our assignment, write a bare declaration there and leave the
assignment. Whether the original had `float x = ...` at the assignment or a bare declaration earlier is a column
question
([11-20-1708](2026-11-20-1708-the-same-condition-columns-in-a-sister-function-mean-the-same-text-so-read-the-sisters-spelling.md)).
Block changes are another matter: a scalar moved into or out of a block is free
([11-20-1050](2026-11-20-1050-a-loop-variable-in-a-block-declared-before-the-header-was-declared-in-the-enclosing-block-and-scalar-scope-moves-are-free.md)),
and scp landed `CVehicleModelInfo::ChooseVehicleColour`'s `pPlayerVehicle` in a block (2396:30, depth 2, under 2392:5),
but a block that changes the control flow isn't: `IsPlayerInPositionForConversation` (43ac40, DotPr at function scope
with no else block) and `CPedAttractor::DeRegisterPed` (5ec5b0, `it2` as a for-init, 151 bytes off) stay ours.

dpos2 (#3929) found three more moves that take an initialiser along, and tagged them #3818: `SetupSuspensionLines` (256
bytes), `DoTailLightEffect` (68) and `SetUpWaterFog` (6). rck (#3935) later took DoTailLightEffect's tag off, because
its location list backs a bare declaration with the zeroes assigned further down. dpos2's 12 moves that left every value
in place all kept their bytes
([11-23-1015](2026-11-23-1015-declare-locals-in-the-order-and-place-libgtasas-decl-lines-and-scopes-show-not-in-the-die-order-of-a-one-line-declaration.md)).

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form that libGTASA or Android contradicts needs no FAKEMATCH tag, and the tags here that rest only on that are
history. The evidence is still how to read what the original wrote.
