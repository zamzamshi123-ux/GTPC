# One slot for values from two blocks is one variable

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** the original stores the results of two separate blocks (two reciprocals, say) to the same stack slot, and
that slot is lower than a local both blocks use. Android writes each block with its own operation (`SideX /= Length;
... CarFrontX /= FrontLength;`), and cl gives each block a C2 temporary of its own (`tv675`, `tv686`). The frame log
(`frame var`) gives each 3 references (`fstp`, `fld`, `fld`), against the shared local's 4, so the local is packed first
and gets the lowest slot. The original's slots are swapped (`CSkidmarks::RegisterOne`, 720930, #583).

**Try:** count the references in the original's own instructions. When each block's temporary can't reach the count it
needs to come first (`frame-model.py whatif <log> <fn> 2:+2,4:+2` puts both temporaries ahead of SideX, as in the
original), the original had one variable for both blocks, which collects all six references. A named local assigned in
each block is then the original's form, not a workaround.
