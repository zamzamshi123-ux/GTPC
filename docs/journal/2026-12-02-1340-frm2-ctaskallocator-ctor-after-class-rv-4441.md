# 2026-12-02: CTaskAllocator() after its class is PC's form, not a FAKEMATCH (#4441, the 11-27 (RV) ruling)

**Done:** FAKEMATCH #4441's tag becomes an (RV) note; the code doesn't change. `inline CTaskAllocator::CTaskAllocator()
{}` stays after CTaskAllocator's class in taskallocator.h, where taskallocator.obj writes its copy as the original
does (69bb60, after ~CTaskAllocator's 69bb40 and ProcessGroup's 69bb50).

**Why the tag was there:** Android's taskallocator.h has `CTaskAllocator() {}` in the class, and the issue read that
as the original's text.

**What libGTASA says (new):**
- The DWARF declares the constructor at taskallocator.h:45, user-declared (no DW_AT_artificial), one line ahead of the
  destructor (:46).
- It has NO record of the constructor's body anywhere: no C1/C2 definition DIE, concrete or abstract, in any unit on
  armv7 (0 hits for `_ZN14CTaskAllocatorC[12]Ev` in the whole .debug_info) or arm64 (no row in the definition table).
  The body only sets the vtable pointer, which every derived constructor overwrites, so clang drops it and keeps no
  inline record. A definition after the class would have left exactly the same DWARF.
- So mobile can't tell the in-class body from the after-the-class one: libGTASA is the same either way, and nothing in
  it decides Android's in-class body.
- By contrast, ~CTaskAllocator has concrete D0/D2 definitions with no decl_line of their own, so it is in the class,
  as ours is.

**What PC's bytes say:** in the class, cl 13 writes the constructor's copy first, ahead of ~CTaskAllocator and the
vtable group (rt2a, #3750 7289785935); after the class, after the group, as the original has it. No in-class text can
make it wait to there: a body that waits goes to the second pass, which starts after CPool's members (~69d980), far
past 69bb60. So PC's bytes accept only the after-the-class form.

Under the maintainer's 11-27 ruling (#3296 7212981592: "where mobile can't tell two forms apart and PC's bytes accept
only one, PC's form IS the original's", with an (RV)-style note), that form is the original's. Both forms build the
same libGTASA, so Android's side needs no change.

**Measured** (main de279f623, `.wt/frm2`): only comments change (the same line count). build.py `matches`
23343eaae1b8ec10 twice. objcmp against main's objects: 470 identical, and the 6 others (the readers Pools, PedGroup and
taskallocator, plus RenderWare's three that always differ) differ only in debug and symbol-table bytes; fncmp: every
function of the three readers keeps its bytes and relocations. Every section of every object being main's, LINK 7's
order, the image, strict, `.bss` and the count windows are main's by construction.
