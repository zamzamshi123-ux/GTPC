# A parameter's member only reached through inline operators is numbered late, in the first operator's order

Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.

Family: floats

**Symptom:** a vector sum's three adds have two components one way round and the third the other
(`fld Target.x; fadd Start.x`, the same for y, then `fld Start.z; fadd Target.z`), and the `commute` lines show that
component's two members with late, adjacent numbers (`_StartCoors$+8$708`, `_TargetCoors$+8$707`) where the others
have early ones (`$28`, `$160`, `$164`, `$167`). Dead locals (1 to 8), declarations ahead of the file (0 to 31), the
operands' order in the source and loop forms don't move it. `CPedPath::CalcPedRoute` (453690), its last 2 bytes.

**Try:** find which members the source names directly. A by-value vector's members get their numbers in the order
the function first names them (`StartCoors.x`, `StartCoors.y`, `TargetCoors.x`, `TargetCoors.y`, in the lines that
work out StartX to TargetY), early. A member that's only ever reached through inlined operators (`Diff = TargetCoors -
StartCoors`, `StartCoors + TargetCoors`) is numbered much later, in the order of the first such statement: Target's z
first there, so it has the lower number and comes second in the add. Moving the sum ahead of the difference turned the
z add round, which is how the rule was checked, but the original computes the sum after the tests. One direct mention
of `StartCoors.z` anywhere in the function gives it an early number and the original's order. Android declares a
`CVector NodeCoors` there and never uses it, so `NodeCoors.z = StartCoors.z;` (a dead store, FAKEMATCH #2182) is where
it went: the three members copied one by one match too, a whole `NodeCoors = StartCoors;` doesn't. So when one
component of a vector expression is off, look for an unused Android local that could have named that member.
