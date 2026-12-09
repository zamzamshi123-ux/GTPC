# A `const_value` on a local assigned in switch arms can still be assign-and-break through a jump table

Family: locals

**Symptom:** libGTASA gives a local a single `DW_AT_const_value`, which reads as "never assigned anything else"
(decompiling.md's line-0 note: "other assignments never happened or were if-converted away"), yet our text and
Android's assign it in every case of a switch and return it after. `CDamageManager::GetCarNodeIndexFromPanel` and
`GetCarNodeIndexFromDoor`: the DWARF's `CarNodeIndex` has const -1.

**Try:** splice the assign-and-break form into Android's file before changing it (loc, #3492). r15c reproduced the
const -1 with it, 44 of 44 bytes: when a switch becomes a table clang drops the arms' debug values, so only the
initialiser's constant is left. Only the name changed, same bytes:

```cpp
    int32 CarNodeIndex = -1;

    switch (PanelIndex)
    {
    case FRONT_LEFT_PANEL:
        CarNodeIndex = CAR_WING_LF;
        break;
```

The same pass read the first compare's column to tell an if chain from a switch, even where the code is a table, as
clang turns if chains into tables too: `CAEDoorAudioEntity::UpdateParameters`'s 155:6 is a `\t\tif(` condition, so its
`AudioEvent` local went for two `pSound->GetAudioEvent() == ...` tests (same bytes).

**Outside a jump table, the splice can show the `const_value` contradicts our text (lds9, #3723).**
`CQuadTreeNode::FindSector(const CRect &)` (5525a0) assigned `ChildIndex` a value in each arm of its if chain and
returned it. libGTASA's DWARF gives `ChildIndex` const -1 (Android's QuadTree.cpp:250), and a splice of our form gives
it a location list (in r0) instead. So the original never assigned it another value: the arms
return their sectors directly (braced if-returns, which also reproduce every row,
[11-21-1958](2026-11-21-1958-a-selects-row-and-column-give-the-source-shape-ternary-if-else-braced-or-not-init-then-if-or-switch.md))
and `Int32 ChildIndex = -1;` is left unused (QuadTree.cpp:157), the same bytes. Read a `const_value` against a local
our text assigns several values as a contradiction only after splicing our form and seeing a location list where
libGTASA has the constant.
