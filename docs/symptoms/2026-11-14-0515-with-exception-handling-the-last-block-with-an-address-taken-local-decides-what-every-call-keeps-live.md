# With exception handling, the last block with an address-taken local decides what every call keeps live

Folded into docs/decompiling.md#exception-handlings-aliases on 2026-11-14.

Family: locals

**Symptom:** a function with exception handling (a local with a destructor) has a local in a slot of its own, in its
frame log (`frame-model.py show`) live with nearly every other variable while its own `live:` lists only itself
(docs/symptoms/2026-11-14-0148-with-exception-handling-the-last-address-taken-local-is-live-with-the-others.md). It's
an address-taken local of the block, in source order, that is the last one to declare an address-taken local, or of
a block round that one. "Declared last" in that file is this, as far as it was tested there.

The rule, from C2.DLL. While it reads the IL (1073b4a0 on), a scope's start (op 2c8h) whose symbols include one whose
address is taken (`[sym+5] & 2`) makes a new alias group (1073be78). The group is that scope's address-taken locals
plus those of the scopes it's inside, and it goes at the head of the list of groups (108707a8). Once the whole IL is
read, a function with exception handling (`[func+84h] & 40000000h`) gets one more alias symbol (107b8851, through
1073a480): the base group, the head of that list (the last group made, not the one for the function's own scope) and
`__$EHRec$`. Every call refers to that symbol as a kind 0Ch operand, and the liveness walk (107778c7, from 10777fc5)
takes each of its locals as used there. So those locals are live from the first call to the last. The set is added
to the live set at each call, but never made the local's own, which is why the marked local's own set is just itself.
Of the group's locals, the symbol keeps only those whose address still escapes. A block whose address-taken local
goes only to inline code adds nothing, and the locals of the blocks round it that do escape are still kept.

Small tests, cl 13 `/O2 /GX`, with an `E` with a destructor in the function, an escaping `t` (`t.N()`, out of line)
in an earlier block, and an escaping `T` at function scope. The tests used a debug copy of C2.DLL that logs each
instruction's alias operands in that walk. In the last block:
- `V z = *q; z.N();`: z's block is the last group, and the EH symbol has `{T, z}`. t is free.
- nothing, `V z = *q;` (trivial copy), `V z;` (empty constructor), `V z; ip(&z);` or `z.I();` (empty inline
  functions), or `dot(z, z);` with its result unused: no group, so t's block is still the last, and t is marked.
- `V z; const V &r = z;`, `V z; V *pz = &z;`, `W w;` where `W() { x = y = z = 0.0f; }`, `V z(1.0f, 2.0f, 3.0f);` or
  `V z = *q; h(dot(z, *p));` (an inline function): a group with z, which doesn't escape, so the EH symbol has only
  `{T}` and t is free. The first five make no code at all. Without T, `h(sub(*q, *p).x)` (an inline function returning
  a `V`) leaves the EH symbol with no locals at all.
- `h((*q - *p).x)` with an out-of-line `operator-`: the temporary's block is the last group, and the temporary is marked.
- Nested blocks: a block's group is made at its start, before the blocks inside it, and has its locals even when
  they're declared after those blocks. Temporaries count too. In DoBulletImpact the four `ApplyForce` temporaries of
  the vehicle case are in the groups of both event blocks, which are in the other arm of the tyre `if`.

**Try:** find the last block, in source order, with an address-taken local after the marked one's. If the original
has an unused local there (Android's DWARF: a local with no location), give it a constructor that writes its members,
or bind it to a reference: that makes its block the last group and frees the marked local, with no code. In
`CWeapon::DoBulletImpact` (73b550) the second vBulletPath's block was the last, which gave a 0x7c frame against 0x6c
and 2410 bytes off. Android's unused `CVector VecTarget;` in the `else` of `if (pHitEntity)` (DWARF line 1949, no
location) as `CVector VecTarget(0.0f, 0.0f, 0.0f);` gives the original's frame. With brackets round the angle
products and the original's case order, it matches. The constructor's arguments are a guess (FAKEMATCH #2403).
