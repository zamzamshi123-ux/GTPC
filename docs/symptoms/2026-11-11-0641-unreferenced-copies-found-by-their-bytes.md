# Unreferenced inline copies, found by comparing the build's objects with the asm byte for byte

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.

Family: tools

**Symptom:** small placeholders (`sub_4044F0`, `dummy_...`) that nothing in `asm/` refers to, in code or data, and that no
alias row names, so the alias-row sweep (compile the file of each alias row that points into asm) can't find them. The
original's linker kept every COMDAT, called or not, and cl emits an inline's copy even where every call to it was inlined,
so most of these are copies some file emitted and nobody called.

**Seen:** the matching build's objects (`build/src/*.obj`, not `.ready.obj`) already hold most of them. Taking every
function symbol of every object with its code (`coff.Object.code_size`), its relocated fields zeroed, and comparing that
with each still-asm game function of the same 16-byte-rounded size in `build/gta_sa_original.exe` (the rest of the slot
`90` or `cc`) gave 1063 address and name pairs. What was kept:

- one name only for the bytes at that address (identical getters of other classes give several, as `mov eax, ecx; ret`);
- the name at no other address: not another candidate, not in `config/matched/`, not in an alias row (that left 272);
- an emitter whose own functions are within 0x400 bytes of the copy, or the copy's unit in `functions.csv`, as the linker
  puts a file's copies with its code (that left 209);
- `try-func.py` saying `matches` from that emitter, which checks each reference's target too: 8 of the first 309 tries
  failed there (`sub_46A6F0`, `sub_4700C0` and others, where `CRopes::PlayerControlsCrane` went to another label).

**Try:** for a file's leftover placeholders, list what the build's objects emit with the same bytes before calling them
unprovable. The getters with no reference are named only by the bytes, the single name, and where they sit, so a copy
near a file that emits it under one name is the most that can be said for them.
