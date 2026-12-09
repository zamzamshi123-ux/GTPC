# A float loop with as many indirect loads as stores stays rolled, so a bound read through the pointer can replace an indexed constant store

Family: loops

**Symptom:** a loop stays rolled only while one constant store goes through an address written from the counter, and
every form that sets the element through a pointer gets copied four times by cl 13. `CSkidmarks::Render` (720640) was
the case: until #4148 its first vertex was set through `vert` but its U by index, which steered cl's unroller
(FAKEMATCH #2732;
[11-24-1647](2026-11-24-1647-a-live-constant-store-through-a-counter-indexed-address-keeps-a-loop-rolled-as-a-dead-ones-did-and-its-position-sets-the-latch-steps-but-it-still-steers.md)).

**Try:** look for the unroller's other gate. unr2 (#4148, 2026-11-25; hooked logging compiles of C2 13.00.9466, kit
`~/.cache/gtasa-pc/fm/unr2/kit/`) read the two gates that keep a counted loop rolled. They are independent: either one
keeps the loop rolled, and if neither fires the factor rule picks 4, or the largest divisor from 10 down to 2 of a
constant trip count. The rules in
[11-15-2159](2026-11-15-2159-cl-13-unrolls-a-loop-unless-it-stores-a-constant-through-an-indexed-address.md) are right,
and the two gates can be made exact:

- **The invariant-store veto** (`lur_check_invariant_store`, 10796aa5, status 15). It fires on a store of a constant,
  or of a local the loop doesn't define, through an address whose base reaches the counter by adds and multiplies
  only. It changes no count, factor or strength reduction. Any named local in that chain breaks it, as a named local
  is defined by a copy: `T *v = &a[i]`, `int k = i * 2; a[k]`, `v + 1`, `&v[1]`, `v++` and `RwIm3DVertexGetNext(v)`
  were each measured. A pointer stepped in the `for` header (`i++, v += 2`) does count, because its definition is the
  counter's update. This is what c2t's by-index U store used.
- **The count gate** (`lur_factor_counted`, 10796530). Count the loop's indirect loads and indirect stores in the
  intermediate code before strength reduction (a load cl has already reused counts once). A float loop whose loads equal
  its stores is never unrolled, whatever its addressing, nor is one with stores and no loads. A call, an `__asm` block
  or a volatile access refuses the loop outright, and 16 or more blocks keep it rolled too. Reading one member through
  the pointer instead of from a local copy adds a load and can flip it.

In Render, with every setter through the DWARF's one `vert` (reassigned for the second vertex, U before V, Android's
order), the loop had 11 indirect loads for 12 stores and was copied (0x650 bytes). Reading the bound through the
pointer in the brightness test, `Point == pSkidmark->NumPoints` where the `for` header keeps `numPoints`
(skidmarks.cpp:187-195), makes it 12 for 12. Then it stays rolled with no indexed store, and its body, latch and
walking-pointer bias (+4) are the original's. libGTASA's columns back it: libGTASA's skidmarks.cpp:501 has the `||` at
20 and the `&&` at 54, a 20-character operand after `Point == `, which is `pSkidmark->NumPoints`. libGTASA's 497:47 puts
`Point++` after a 9-character bound, so the `for` header keeps `numPoints` (a DWARF `const int32` at libGTASA's line
496). The landed loop is skidmarks.cpp:189-221.

The 35 bytes left were outside the loop: the outer `aSkidmarks` walking pointer biased at +340 for the original's
+332. The pairing routine (10742b27) pops address candidates in statement order, and on a tie the later candidate
survives and absorbs the rest. RemoveTime's and NumPoints' candidates tied at 4 uses each, so NumPoints survived.
`switch (pSkidmark->Type)` for `aSkidmarks[C].Type` (skidmarks.cpp:149) was the only one of 12 single spellings that
gave the same bytes. That switch is libGTASA's form too, not a departure from it: unr2 read libGTASA's 452:23 as the
`[` of `aSkidmarks[C]`, but clang gives a member read the member name's column, so 452:23 is `Type` in
`switch(pSkidmark->Type)` (aud62, #4150;
[11-25-1842 (member column)](2026-11-25-1842-clang-puts-a-member-reads-row-at-the-member-names-column-for-an-array-element-as-for-a-pointer-so-the-operands-length-not-a-bracket-tells-the-spellings-apart.md)).
The original read these members through `pSkidmark`.

Other forms measured (`runs/results.tsv`): a pointer stepped in the `for` header stays rolled but steps the vertex
last (55 bytes off); both vertices by index have the wrong latch (31 to 108); Android's form, the second vertex by
index, has the latch's steps in another order. Two pointer families, one by index and one through a pointer, never
merge in the first pairing, and the later survivor sets the bias.

aud62 (#4150) reproduced both gates with its own hooked compiles (`~/.cache/gtasa-pc/fm/aud62/lur/`). The veto:
`buf[i].u = 0` kept the loop rolled (base defined by an add of the counter), `Vx *v = &buf[i]; v->u = 0` was unrolled
four times (base defined by a copy), and `for (...; i++, v++)` kept it rolled. The count gate: 3 loads and 3 stores
stayed rolled; the same with one member copied to a local first (3 stores, 2 loads) was unrolled, as was 2 loads for
3 stores. Render itself: the landed form counts 12 and 12 (factor 0) with the latch `inc edi | add esi,4 | add eax,72 |
add edx,12` (SidesX, vertex, aPoints); `Point == numPoints` counts 11 and 12 and unrolls to 0x64c bytes.

**Issues:** #2732: closed by unr2's #4148 (same bytes); aud62's audit (#4150) found it sound and corrected the switch's
evidence (comment and docs only).
