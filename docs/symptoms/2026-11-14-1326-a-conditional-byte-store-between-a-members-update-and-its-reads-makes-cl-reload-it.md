# A conditional byte store between a member's update and its reads makes cl reload it

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** the original updates a float member with `fst` and compares the value still on the x87 stack (`fcom
[esi]`), while Android's `m_fAngle += m_fAngVel;` makes cl store it with `fstp` and `fld` it again before each compare.
`CDoor::Process` (6f4040, #2396): between the `+=` and the tests sits `if (!(m_nDirn & 0x80)) m_nDoorState = 0;`, a
byte store in a block of its own. With that `if` moved ahead of the `+=` (a probe, not the original's order: libGTASA's
rows have it after), cl keeps the sum on the stack exactly as the original does; with it after, every form of the member
update reloads (`m_fAngle = m_fAngle + m_fAngVel`, `m_fAngVel + m_fAngle`, a byte store through an `int8 *` or `bool *`,
a float global stored there instead). Only a named float local survives the block, which is why the matched text has
`fAngle`, a local the DWARF doesn't list.

**Try:** nothing found yet that keeps the member's value across the conditional store: the forwarding stops at the
block, not at what the block stores. A form that matches without the local has to make the store not a block of its own
or put the member's reads in the store's block.
