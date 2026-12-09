# A run of declaration-less lines in a class's DWARF, in its groups' order, is where mobile dropped members, and PC's copy order confirms it

Family: classes

**Symptom:** PC has inline helpers that neither Android nor libGTASA's DWARF declares, so they were written as free
functions or as file-local copies, and tagged. CStreaming's txd pair (PC 407100 and 40c180, which call
`RequestModel`/`RemoveModel` with `index + RESOURCE_ID_TXD`) were tagged that way (FAKEMATCH #3258). Mobile streams no
txds, so it has no use for them.

**Try:** look for a gap in the class's declaration lines. clang emits every member the class declares, even body-less
and unused ones (CStreaming::GetMemoryUsed has a DIE), so a run of lines with no member inside a class is text that
mobile dropped or `#if`'d out. libGTASA's CStreaming has LoadInitialWeapons at its Streaming.h:363 and
RequestCollisionModels at :372, with nothing declared at 364-371. The class's other gaps are 2-line section breaks
(336-337, 353-354) and one of 12 lines (427-438), so a gap alone is weak. What places the pair is the order of its
neighbours: the resource groups' helpers follow the resource ids, each group followed by one blank line (COL 372-374,
IPL 376-378, DAT 380-381, IFP 383-386, RRR 388-389, SCM 391-394, ids 25000 to 26230), and TXD's id (20000) comes before
COL, which is exactly the gap. r4g (#4157) declared both there as CStreaming statics (main's Streaming.h:208-214),
RemoveTxd in the class and RequestTxd's body in streaming.cpp:155, named under the naming rule. The +3 they cost was
paid by leaving out DWARF-only CVector::Eq (-3)
([11-25-1706](2026-11-25-1706-a-dwarf-only-declaration-nothing-defines-can-be-left-out-to-widen-a-room-as-well-as-put-in-to-pay-for-a-move.md)),
with the same bytes. Renaming a matched free function to a member also renames its config/matched symbol and alias
rows; try-func reports `?X isn't in src/...` until that's done (precedent #4149).

aud66 found stronger evidence in PC's own object: cl 13 writes a unit's late run of inline copies in the inlines'
declaration order
([11-23-0709](2026-11-23-0709-a-units-copies-of-one-headers-inlines-come-out-in-the-headers-declaration-order.md)).
With RemoveTxd a free function after the class, its copy came last in streaming.obj's late run, and `link7.py
--compare` flagged 40c180 out of place. As a CStreaming member declared ahead of the IFP group, it comes first
(RemoveTxd, RequestAnimations, RemoveAnimations, RemoveScript), as the original's 40c180 does, and link7 stops
flagging it. A free inline that calls `CStreaming::RemoveModel` can't be defined ahead of the class, so the original
declared it in the class, before the IFP group. The early run agrees: RequestTxd's copy 407100 sits right before
RequestAnimations' 407120. RequestAnimations' own copy is still in the late run where the original has it at 407120,
which was the same before #4157.

So a DWARF gap that sits where the class's ordering puts a missing group, together with copies in the exe that
follow the class's declaration order, is evidence of class membership and of where the declaration goes. Class
membership needs no tag in any case (CONTRIBUTING, #3296 item 1).
