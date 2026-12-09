# The same condition columns in a sister function mean the same text, so read the sister's spelling

Family: flow

**Symptom:** two sister functions (one callback per store, a copy per class) have the same structure in ours and
libGTASA's rows look alike, but ours were written apart and only one of them puts its tokens at the rows' columns.

**Try:** compare the rows column for column, and where they're equal take the sister's text as the spelling, not only
its structure. `SetIfIplIsRequiredReducedBB` (404690, IplStore.cpp) and `SetIfCollisionIsRequiredReducedBB` (410470,
ColStore.cpp) both have their area test at :5 (the `entityAreaCode` load) and :37 (the `cbz` of the `&&`) on the
continuation line (870 and 331). IplStore's text fits it at two tabs: `((` at 3-4, `entityAreaCode` at 5, the `&&` at
37 after a 13-character `AREA_MAIN_MAP`. ColStore's `(entityAreaCode != 0 && ...` put the name at 4 and the `&&` at
24, so aud8 (#3609) wrote ColStore's as IplStore's, same bytes (`AREA_MAIN_MAP` is 0):

```cpp
    if (pColDef->bb.DoesIntersect(posn, -80.0f) &&
        ((entityAreaCode != AREA_MAIN_MAP && pColDef->interior) ||
         (entityAreaCode == AREA_MAIN_MAP && !pColDef->interior)))
        pColDef->required = true;
```

The structure (one `if`, the call line and the continuation adjacent) had already been read as the same in both by nst
(#3602); only the columns showed the spelling. A sister function's `if (` column also settled the indentation in
[11-20-0136](2026-11-20-0136-two-if-rows-at-one-column-and-a-ret-at-the-brace-are-returning-ifs.md).

**A sister's plain assignment tells `x = ...` from `float x = ...` (scp, #3746).** A declaration with an initialiser
puts the `=` and the value further right than a plain assignment by the type's width, so where the DWARF declares a
local on an earlier line than the row that assigns it, compare that row's columns with a sister function's plain
assignment. `CAEScriptAudioEntity::PlayResidentSoundEvent` (4ec550) has `fEventVolume` declared on 1392 and its
assignment row at 1398:24/25, the same columns as `CAEDoorAudioEntity::PlayDoorSound`'s (4dc6d0) plain
`fEventVolume = m_pAudioEventVolumes[...] + fVolumeOffsetdB;` at 206:24/25, whose DWARF declares it on 196. So both
declare it at the top and assign it later (AEScriptAudioEntity.cpp:189, 195; AEDoorAudioEntity.cpp:82, 92), the same
bytes as before
([11-21-1958](2026-11-21-1958-reordering-plain-local-declarations-is-byte-neutral-under-cl-13-so-declare-where-the-dwarf-does-and-leave-the-assignment-in-place.md)).
