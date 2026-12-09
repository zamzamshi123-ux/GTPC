# A dot product's argument order only matters when both arguments keep a reference temporary

Family: floats

**Symptom:** `DotProduct(a, b)` and `DotProduct(b, a)` (or `a + b` and `b + a` with the inline `operator+`) compile the
same in one function and turn every product round in another, and libGTASA's inlined-parameter DWARF wants the order
cl doesn't give (#3487). In test files (crC, `run-tool try-func.py <file> --keep` plus the logging compiler's `commute`
lines): an argument that's a variable, `*p`, a global or a reference parameter is put in place of the inline's
parameter, so the order follows its kind and number and the argument order changes nothing (`*p` against
`e->GetMatrix().GetUp()`, a local, a global, `m_v` against `*p`). An argument that's a member reached through an
expression (`m_v`, `q->m_w`, a call's result) keeps a reference temporary `$T`. Two of them are numbered as a pair,
n and n+1, the left argument n+1 in a small function, so the LEFT one is loaded first in all three products. The x
product ranks by n mod 8 (`[$T+0]`) and the y and z products by n itself (`[(add $T #4)+0]`), so at a multiple of 8
the x product goes the other way from y and z: CVehicle::ProcessBoatControl's forward speed (6dbce0, `$1271`/`$1272`),
and CCarCtrl::FireHeliRocketsAtTarget's `operator+` (42b270). Spellings don't swap a pair for free: a `(CVector)` cast,
a by-value helper and `CVector t = a; t += b;` copy to the stack, and `t.FromAdd(a, b)` orders x one way and y, z the
other (each member statement is sorted on its own).

**Try:** with one kept `$T` and one put-in-place operand, swapping the arguments moves the `$T` by one number (the
arguments are numbered right to left), so one more named local referred to anywhere in the function (front-end
temporaries come after all of them) undoes the swap. Look for one the DWARF shows: ReportCollision (4dba10) got the
DWARF's `DotProduct(*pvNormal, ...GetUp())` from the original's dead `bBottomedOut` stores (next file). With two kept
`$T`s, the locals count doesn't reach every order: 1-7 probe locals never matched ProcessBoatControl or
FireHeliRocketsAtTarget in the DWARF's order (both stay FAKEMATCH #3487).
