# A one-case switch that returns is `if (x != K) return b; return a;` under cl

Family: flow

**Symptom:** libGTASA compares a value with one constant at a bare statement column (the `switch` keyword's,
[11-20-1052](2026-11-20-1052-a-switchs-compare-chain-takes-the-switch-statements-column-an-if-chains-the-conditions.md)),
the matching return is one level deeper (a case body), and Android's text has `if (x == K) return a; return b;`,
which is bytes off under cl.

**Try:** write the one-case switch. cl 13 keeps its fall-out order, so it gives the same bytes as ours `if (x != K)
return b; return a;`, where `if (x == K) return a; return b;` swaps the blocks. `FxManager_c::GetParticle` (4a93c0,
fxManager.cpp; nst #3602): the compare is at 911:2 (depth 1, the `switch`'s column: an r15c splice of a switch gives
+2:2, the if forms +2:6 or +2:9) and RemoveHead's return at 915:24 (depth 2). Android's `if (==) return RemoveHead;
return NULL;` is 11 bytes off at +6; this matched:

```cpp
Particle_c *FxManager_c::GetParticle(int8 primType)
{
    switch (primType)
    {
    case FX_PRIM_EMITTER:
        return (Particle_c *)m_emitterParticleList.RemoveHead();
    }

    return NULL;
}
```

Lines 916-923 of the original (eight more lines inside the switch) aren't reproduced; nothing in the rows says what
they held. Switches with more cases behave otherwise: a 2-4 case switch on PC can be a compare chain cl won't give
from a switch ([11-20-1530](2026-11-20-1530-libgtasas-jump-table-for-a-small-switch-is-a-compare-chain-on-pc-that-cl-wont-give-from-a-switch.md)).

A one-case switch that doesn't return is still a switch, and the row shows it by the load's column as well as the
compare's (aud33, #3941). `CBoat::Render` (6f0210) tests the coast guard's model before drawing its extras. libGTASA's
row 694 has `ldrh r0, [r4, #0x26]` at :9 and `cmp.w r0, #0x1d8` / `bne` at :2. That is the layout of the function's
other switch at 595 (`ldrsh.w` at :9, the `sub`/`cmp`/`bhi` at :2): the compare at the keyword (`switch(` one tab deep)
and the load at the member. In r15c splices of Android's boat.cpp, `if (m_nModelIndex == 472)` puts the load and the
compare both at the condition's start, and `GetModelIndex()` moves the load into Entity.h. The same function's skimmer
`if` is that shape: the compare at 577:5 and the load on `Core/Entity.h:239:40`. Only `switch (m_nModelIndex) { case
MODEL_COASTG: ... }` gives 694's two columns, and it landed with the same bytes (boat.cpp:719-721). So when a compare
sits at a keyword's column, read the load's row as well. A load at the member's column in the main file is a switch on
the member. A load on the getter's header line is a switch on the getter: `CBoat::PreRender` (6f1180) has `ldrh r0, [r6,
#0x26]` on `Core/Entity.h:239:40` and the compare at the keyword, 415:2, and swi (#3956) wrote it as `switch
(GetModelIndex()) { case MODEL_MARQUIS: ... }`, same bytes (boat.cpp:235).
([11-23-1237](2026-11-23-1237-a-getter-against-a-member-read-is-settled-by-a-main-file-row-at-the-members-load-column-not-by-a-missing-inlined-record.md)
has the getter-against-member side of the same row.)

swi's sweep of every paired test, with its if-converted, body-row and chance-pair rules and the one switch that became
an `if`, is in [11-23-1635](2026-11-23-1635-a-compare-at-the-switch-keywords-column-is-a-one-case-switch-when-the-operands-load-or-the-case-bodys-row-three-lines-down-confirms-it-a-braced-arms-closing-brace-puts-a-locals-select-there-too.md).
