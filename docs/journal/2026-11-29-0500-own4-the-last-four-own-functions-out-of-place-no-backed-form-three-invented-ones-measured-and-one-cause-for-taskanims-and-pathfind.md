# 2026-11-29: #3750 (own4) the last four own functions out of place: no backed form, three invented ones measured for a ruling, and one cause for TaskAnims and pathfind

**Asked (maintainer, 2026-11-29):** after rpl's #4359 four own functions are out of place, and the draft switch #4308
needs none: StencilShadows' 711160 and 7111f0, TaskAnims' `~CTaskComplexPlayHandSignalAnim` (61bdf0) and Timer's
UpdateVariables (5618d0). Re-examine each with today's rules (rpl's implicit-member rule, the `??_G` and vtable-anchor
rules, the `.pch` offset rule), land what's backed, and bring the rest as options with numbers.

**Answer:** nothing backed gives any of the four, so this entry is docs only and src/ and tools/ don't change. Each has
a form that puts its object fully in place with the same bytes and `.bss`, but each is invented, so they're measured
for a ruling. Measured on main d958d637b (after #4359 and #4362): own **4**, copies (seq2) **198**, LINK 7 image
**48,297** bytes differ (patched 46,752).

## The four, by cause

Black boxes are trial compiles of the unit with the build's flags and `.pch` (wp5's `ut.py`), and each own function's
`ex` offset against the `.pch` records it reaches (pch5's `waits.py`). Kit: scratch `own4/`, backed up in
~/.cache/gtasa-maintainer/own4/.

### Timer: UpdateVariables

- **Cause:** the `.pch` offset rule. UpdateVariables inlines `CMaths::Min` (Maths.h, `.pch` 0x31a4) at `ex` 0x153d, and
  Timer.cpp's whole own IL is shorter than the gap (wp1, pcw), so it waits to the end of the unit. The original has it
  in place after Shutdown. Its caller Update is held by its forward call in both, as the original's 561b10 has it.
- **The empty `.pch` (EMPTY_PCH_UNITS) doesn't do:** it puts UpdateVariables in place, but Timer.obj's `.bss` changes
  (bssdump: 9 of its 20 symbols move, ms_fSlowMotionScale to m_snTimeInMillisecondsNonClipped) and the image gets
  worse, 63,687 → 66,183 on 57c29bc18. That agrees with pchx: Timer.cpp's `.bss` needs precompiled.h's Timer.h.
- **Invented form (option T):** Min written out as its own `if`/`else` in UpdateVariables, ahead of SetTimeStep. Same
  bytes, `.bss` the same, the unit in place. It contradicts the DWARF (solo11: Min and SetTimeStep are line 394's two
  inlined calls), so it's FAKEMATCH.

### TaskAnims: ~CTaskComplexPlayHandSignalAnim

- **What the original has:** the destructor one round late, at 61bdf0, between CTaskSimplePlayHandSignalAnim's
  ProcessPed (round 2, its forward call to StartAnim) and CTaskSimpleRunNamedAnim's group (round 3), and its `??_G`
  (61c0d0) a round after it, last in the unit. Ours writes it in pass 1 right after its constructor and GetTaskType's
  copy. Everything else in the unit is in the original's order.
- **Today's rules don't give it:** its only own-unit references are external functions (RemoveRef, RemoveAnimBlockRef,
  RemoveModel, `~CTaskComplex`, which is Task.cpp's own 61a3d0, not an implicit member). Its `.pch` inlines are
  GetAnimationBlock(int) (0x812b) and CStreaming::RemoveAnimations (0xc440), far below its `ex` 0x4685d. libGTASA's
  DIE (TaskAnims.cpp:728) inlines only GetModelInfo, GetNumRefs and RemoveAnimations, and the class has no member with
  an implicit destructor (DWARF headers, TaskAnims.h:379).
- **One cause for this and pathfind (new):** a probe that makes RemoveAnimations wait (a body for
  `CStreaming::RemoveModel` at the end of TaskAnims.cpp, pth3's s4 probe; it would never link) gives **TaskAnims.obj
  exactly the original's order**, the destructor at 61bdf0 and `??_G` last: own 0, copies 0. pth3 found the same for
  pathfind: with RemovePathRegion waiting, its copy and Shutdown come out where the original has them. So in the
  original both Streaming.h wrappers, RemoveAnimations (IFP) and RemovePathRegion (DAT), were bodies that waited in
  the units that inline them, while RemoveIpl and RemoveCollisionModels didn't (pth3: their copies sit in their head
  runs). ControlSubTask, which inlines RequestAnimations, is in place in the original, so it's the Remove pair only.
  No `.cpp` form reproduces it (pth3); it's a header or `.pch` difference not yet found. If one is, it frees both
  objects (about 3.4 KB here and pth3's 5.2 KB) and retires #4216's Shutdown block.
- **Invented form (option A):** a dead forward call at the destructor's top, `if (0) UseFatHands(NULL);` (any later
  own function does: CreateSubTask, GetAnimIdForPed too). The destructor waits a round, and the unit is in the
  original's order with the same bytes and `.bss`. FAKEMATCH.

### StencilShadows: 711160 and 7111f0 (GetStencilShadowDistSq, ...DistSq2)

- **Cause:** both inline CVector::Magnitude, which waits in every unit (its in-class body inlines MagnitudeSqr, defined
  after the class; the original held it too, mag), so they're held to the end of pass 1, after RemoveStencilShadow.
  TransformIntoWorldSpace's `.pch` gap (Placeable.h read at `ex` 0x20c5, CVector(const RwV3d &) at 0x34ff) isn't what
  holds them: Camera.h and Entity.h after World.h take TransformIntoWorldSpace to 0x70b1, its copy comes out early,
  and the two still wait on Magnitude's copy. The empty `.pch` doesn't move them either.
- **What the original has:** they're in place, ahead of Init. Since they're held either way, the original held what
  follows them too: Init, Shutdown and RenderStencilShadows (uk3), with ShutdownStencilShadows, CreateStencilShadow and
  RemoveStencilShadow following through their calls, all in definition order after the two. None of the three has a
  hold in its text: no forward call, no late or precompiled inline, no implicit member, no `delete`.
- **Invented form (option S):** a dead call to the held GetStencilShadowDistSq at the top of each of the three:
  `if (0) GetStencilShadowDistSq(pEntity, *pointOut);` in Init, `(m_pOwner, *pointOut)` in Shutdown and
  `(NULL, *pointOut)` in RenderStencilShadows. A call to a waiting own function waits too, so all six come after the
  two in definition order: own 0, copies 0, same bytes and `.bss`. Holds for Init and Shutdown alone leave
  RenderStencilShadows ahead of the two; forward calls to later functions (ShutdownStencilShadows,
  CStencilShadows__Process) hold them a round too late. FAKEMATCH. 710d50 (count-fragile) keeps -8..+8 with it.

## Numbers

Per option on 57c29bc18's code (before #4359 and #4362), and together on d958d637b:

| | own out of place | copies (seq2) | LINK 7 image, bytes differ (patched) | `.bss` |
|-|-|-|-|-|
| main 57c29bc18 | 9 | 200 | 63,687 (62,150) | |
| A: TaskAnims dead forward call | 8 | 199 | 60,031 (58,494), −3,656 | same |
| S: StencilShadows three dead calls | 7 | 200 | 62,196 (60,659), −1,491 | same |
| T: Timer Min written out | 8 | 200 | 63,060 (61,523), −627 | same |
| Timer on the empty `.pch` | 8 | 200 | 66,183 (63,884), +2,496 | **Timer.obj differs** |
| main d958d637b | 4 | 198 | 48,297 (46,752) | |
| A + S + T on d958d637b | **0** (0 of 473 objects) | 197 | **42,523** (40,978), −5,774 | same |

Every row's build `matches` and relinks with ld. With all three, LINK 7's `.text` in place goes 0x421528 → 0x422a62
(99.09% → 99.22%) and `.rdata` 99.68% → 99.71%; `.data` and `.bss` don't change (bssdump: 0 of 473 objects). The
three edits are `options-AST.patch` in the kit.

## For a ruling

- A, S and T are each a FAKEMATCH with a cleanup issue if accepted, the same kind as #4349's dead reference: an
  invented hold (A, S) or an inline written out against the DWARF (T). With all three, #4308's condition of 0 own
  functions out of place is met.
- The lead worth more than the forms: what made the original's CStreaming::RemoveAnimations and RemovePathRegion wait.
  One answer frees TaskAnims (A unneeded) and pathfind (5.2 KB, #4216's Shutdown block).
