# An inline's bool argument in a function with EH is a byte range that takes al

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** a byte temporary (a masked flag stored through an inline setter, `mov al, byte ptr [flags]; and al, 1;
mov [esi+0Ah], al`) takes al where the original takes the next register round eax/ecx/edx (cl after a `lea eax` for a
call's argument), and every scratch register after it is one turn behind. Every form of the argument gives the same al:
`!= 0`, `(bool)`, `? true : false`, a bool local. The function has exception handling somewhere (a `new T[n]` of a class
with a destructor, anywhere in it), and the setter takes a `bool`.

**Why:** cl 13 gives short-lived scratch temporaries (a call argument's `lea`, a memory operand's load) their registers
after colouring, in turn round eax, ecx and edx. They don't appear in the colour log. A range the colourer handles
doesn't take a turn: it gets the first register its pick allows, in the order eax ecx edx esi edi ebx ebp. In a function
with EH, an inlined call whose `bool` parameter gets an argument that reads memory keeps a front-end `$T` for it: a
global, an address-taken local or a member all do, but a plain parameter doesn't. That `$T` is a range of its own,
`$T13050 ... free: eax ecx edx ebx`, which only byte registers can hold, so it takes al. Without EH, or with a `uint8` or
`int` parameter, there is no `$T`, and the masked byte is an ordinary scratch temporary that takes its turn. A test of a
byte (`mov al, [b]; test al, al`, or `test al, 1`) takes al without a turn in every function. This was checked on tiny
cases in the logging compiler (the cases are kept in ~/.cache/gtasa-pc/ida/bytereg/kit): in an EH function, `p->comp = f & 1` gives cl,
`p->SetCompressed(f & 1)` gives al, and an if/else calling `SetCompressed(true)` or `SetCompressed(false)` gives cl again.
cl folds that if/else into the same `and` and store, and the constant arguments need no `$T`.

**Try:** if the function has EH and the byte goes through a bool inline, look for an if/else in the original passing
true or false. libGTASA shows it. The test is on one line, and the one inlined call left after clang merges the two arms
has the call line of the LATER arm. `CAnimManager::LoadAnimFile` (4d47f0) tests iFlags at line 1112, with `if(`
columns, and its SetCompressed has call line 1118. Written as `if (iFlags & CANIMBLEN_FLAG_COMPRESSED)
pAnim->SetCompressed(true); else pAnim->SetCompressed(false);`, it matched in full. The `$T` had also moved `new`'s result
out of esi and kept pAnim in esi, the draft's other open difference.
