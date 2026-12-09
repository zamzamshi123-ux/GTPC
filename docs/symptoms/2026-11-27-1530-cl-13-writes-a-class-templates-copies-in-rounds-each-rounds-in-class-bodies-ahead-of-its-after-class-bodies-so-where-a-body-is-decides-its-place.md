# cl 13 writes a class template's copies in rounds, each round's in-class bodies ahead of its after-class bodies, so where a body is decides its place

Family: calls

**Symptom:** a unit's class-template copies (`CPool<...>` members above all) come out in another order than the
original's, though they're declared in libGTASA's order. Moving a declaration doesn't change anything (cpo's trial E,
GetSlot's declaration on the DWARF's line, #4249), and in a run of copies for several classes a member comes after
every class's other members rather than with its own class (Pools.obj's 17 `CPool<...>::Flush` copies, 54fa10-54ff10,
after every pool's GetIsFree, SetIsFree and SetReference, 54f6d0-54f9f0).
[11-27-0958](2026-11-27-0958-cl-13-writes-class-template-copies-at-the-units-end-classes-in-the-order-their-complete-type-is-first-needed-members-in-declaration-order.md)'s
T3 ("inside a class, declaration order") holds only among members whose bodies are on the same side of the class's
closing brace.

**Try:** read the run as rounds with two phases, and put each body on the side of the class libGTASA's DWARF has it
(a specification DIE with a `DW_AT_decl_line` and no `DW_AT_decl_file` is a body after the class in the declaration's
header, as in [11-25-1200](2026-11-25-1200-a-class-templates-in-class-member-calling-another-templates-member-waits-to-the-end-of-the-unit-and-libgtasas-dwarf-has-those-bodies-after-the-classes.md)).
The rule, from black-box units on cl 13 with the game's flags and no precompiled header (tpl's scratch `t/a.cpp` to
`t/j.cpp`, `cc.py`):

| test | source | `.text` order |
|-|-|-|
| a | P<int>'s X, G, Y, H, Z declared; X, Y, Z in the class, H then G after it; u1 calls Z, H, Y, G, X | X, Y, Z, G, H, u1 |
| b | a with H declared before G | X, Y, Z, H, G, u1 |
| f | in the class A, B; after it C, D; u1 calls `pf->D` first, then P<int>'s and P<float>'s in a mixed order | P<float> A, B; P<int> A, B; P<float> C, D; P<int> C, D |
| g | f with globals `P<int> gi; P<float> gf;` | P<int> A, B; P<float> A, B; P<int> C, D; P<float> C, D |
| i | in-class A calls in-class B (recursive, not inlined); after the class G; u1 calls G, A | B, G, A |
| j | in-class A calls after-class K; after the class G declared before K; u1 calls G, A | G, K, A |
| c, d | after-class G (P<float>, P<int>) calls in-class Y and after-class K, in either order in its body; in-class X2 calls after-class H | X, H, Y, Y, K, K, then the waiting X2, G, G |
| h | after-class G1 calls Y and K, G2 calls Z | P<float> Y, Z; P<int> Y, Z; K, K; then G1, G2 per class |

- **R1. Rounds.** Round 1 is the members the unit's own (non-template) code names. Each round has an **in-class
  phase** and then an **after-class phase**: first the members whose bodies are inside their class, then those defined
  after it.
- **R2. Inside a phase**, class by class in the order the specialisations were first instantiated (a global or `p->`
  of the type, [11-27-0958](2026-11-27-0958-cl-13-writes-class-template-copies-at-the-units-end-classes-in-the-order-their-complete-type-is-first-needed-members-in-declaration-order.md)'s
  T2), and members in declaration order (a, b, f, g). Body order and use order don't count (a, d).
- **R3. What an in-class body names** joins the same round: an in-class member its own phase (i: B before G), an
  after-class one the round's after-class phase (j: K after G, both after A's phase).
- **R4. What an after-class body names** goes to the next round, in its two phases (c, d, h: Y before K though G names
  K first).
- **R5.** A copy that inlines one not yet compiled waits for a later pass, as any function does (the waiting ones then
  come in their instantiation order).

So a member's side of the brace decides its phase, and its declaration only its place inside the phase. The original's
copies fit libGTASA's Pool.h layout (in the class GetStorageSize, GetSize, GetIsFree, GetReference,
SetCanDealWithNoMemory, SetIsFree and SetReference; after it the constructors, the destructor, GetNoOfUsedSpaces,
Init, Flush, Empty, New, Delete, GetSlot, GetAt, SetNotFreeAt, GetIndex, GetJustIndex(_NoFreeAssert) and IsValidPtr,
Pool.h:107-424):

- Pools.obj: Initialise and ShutDown name the constructors and destructors (after the class: they wait), whose bodies
  name SetIsFree, SetReference (round 2, in-class) and Flush (round 2, after-class): every pool's flag accessors,
  then every Flush. Main had Flush in the class, so each pool's Flush came with its accessors (17 copies out of order).
- OctTree.obj: SetCanDealWithNoMemory (in-class, round 1), then the constructor, Flush, GetJustIndex and GetSlot
  (after-class, round 1, in declaration order), then GetIsFree, GetReference, SetIsFree, SetReference (round 2), then
  the waiting destructor, Init, New and Delete (5a6e30-5a73c0).
- entryexits.obj: GetSize, GetIsFree, SetCanDealWithNoMemory; GetJustIndex, GetSlot; GetReference, SetIsFree,
  SetReference; Flush (43edc0-43eeb0).

**The cost.** An after-class body costs 1 symbol plus 1 per parameter in every unit that reads the header (il-dump
of Pools.cpp's CheckPoolsEmpty: Flush +1, the DWARF's whole layout +30, the sum of its 16 moved bodies' 1 + parameters
exactly). Pool.h is in the precompiled header, so that's every cl 13 unit: the whole layout breaks Camera's 51a740
and 51b850, 55d0e0 and PedGroup's 5f8180, as cpo's trial B did. Flush alone (+1) fits every window.

**Measured** (tpl, #3750, on main 631c4d8fc; seq2 = cpo's census of LINK 7's copies out of order, each in the object
LINK takes it from):

| Pool.h | symbols | build.py | copies out of order (seq2) |
|-|-|-|-|
| main (everything but GetSlot in the class) | 0 | matches | 1,126 |
| **Flush after the class (landed)** | +1 | matches | **1,109** (Pools 17 → 1) |
| the DWARF's whole layout | +30 | 51a740, 51b850, 55d0e0, 5f8180 differ | 1,089 (and IplStore, entryexits, OctTree, ColStore, stuntjump, Ped, PedAttractor) |

A part of the layout is worse than none: with Flush after the class, moving one more cost-1 body out as well
(`~CPool`, GetNoOfUsedSpaces, Empty or `New()`) puts more copies out of order in the 38 units with CPool copies, not
fewer (tpl's tsum.py: 2,056 with Flush alone, 2,082, 2,077, 2,057 and 2,106, against 2,036 for the whole layout and
2,073 on main). A member's place depends on the side its callers are on as much as its own, so the layout pays off
only whole. The count windows on the Flush tree (count-windows.py --shifts -3:6) leave a joint room of -2..+1
(PedGroup's 5f8180 to +1, train's 6f8170 from -2), so the whole layout needs a backed payment of +34 (or -30) first.
