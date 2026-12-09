# A reader cl folds late keeps a dead store only when live code uses the value twice

Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.

Family: locals

**Symptom:** the original stores a value it never reads, in a slot it SHARES with other locals or a dead argument
(`mov [esp+N], reg`, or `xor r, r; mov r16, [m]; mov [esp+N], r` for a 16-bit value), sometimes hoisted to a loop's
preheader or right before a `return`. An escaped local (its address in any tuple, `if (0)` included) keeps the store
but gets a slot of its own: in 455000 `&WeaponType` under `if (0)` or a false flag gives `sub esp, 14h` where the
original has 10h. A reader under a false local flag (`bool bDebug = false; if (bDebug) printf("%d", x);`) that reads
the value ONCE leaves nothing: cl forwards the copy to its source (`x = p->m` becomes `p->m` in the dead block), and
`p` is live anyway. The same goes for a switch on it, a test with constant arms (`if (mi > 10) s = 1;`), a single
`s = tab[mi]` or a `?:` written inside the dead block.

**Try:** have LIVE code that only feeds the flag's block use the value twice, e.g. in a test and in an arm:
`if (x) s = tab[x]; else s = gi; if (bDebug) printf("%d", s);`. Then x's copy isn't forwarded, the test and arms die
only when the flag is folded, after dead-store elimination, and x's definition is left as a store with no lifetime in
any free slot (tiny cases t30-t41 in helpers/deadst). With it, with no volatile:
455000 `CPickups::RenderPickUpText` matches (WeaponType in the scale conversion's slot); 563950
`CWorld::TestForBuildingsOnTopOfEachOther` matches, with all of World.cpp (both positions in one 12-byte slot with
integer moves, the model index zero-extended once in the preheader into `list`'s slot, the next pointer kept in esi);
68dc60 `CTaskComplexKillCriminal::CreateFirstSubTask` gets its exact store in pPed's slot before the `return NULL`
(its layout still differs). In all three libGTASA has a run of lines with no rows where the store is (pickups.cpp
2560-2770, World.cpp 4740-4749, TaskPolice.cpp 1531-1534/1539-1556), so the original had code there that clang
compiled to nothing, but its text isn't known. A form like this is invented text: keep it out of matched code unless
Android's text or the DWARF backs it, and use it to tell a late-folded reader from an escape or `volatile`.
