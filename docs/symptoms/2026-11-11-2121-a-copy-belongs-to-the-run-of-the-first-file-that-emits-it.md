# A copy belongs to the run of the first file that emits it, so its only slot there is its address

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.

Family: tools

**Symptom:** an unreferenced inline copy whose bytes several names share, or whose name has the same bytes at another
address, so neither the name check nor the "one name left" rule of 2026-11-11-0641 settles it.

**Seen:** the linker keeps the copy of the first object that has it, so a name lands in the run of copies of the first
file, in `.text` order, that emits it (2026-11-11-0741). Measured on matched copies (not std::): the first object that
emits the name, by where its first matched real function is, is also the file of the next matched real function after
the copy for 3493 of them, and isn't for 166. Most of the 166 are files whose earliest matched real function is away from
the rest of their code: Camera.cpp's `CCamera::IsSphereVisible` at `420c40` puts Camera.cpp ahead of carctrl.cpp and
others, and TaskCar.cpp/TaskBasic.cpp and boat.cpp/Vehicle.cpp swap the same way.

So, for a name `N`: take its first emitter `F`, and the still-asm slots of `F`'s run (those whose next matched real
function is `F`'s) that have `N`'s bytes, relocations masked, with no reference of `N` landing elsewhere. If there's one,
`N` is there: the other names with those bytes don't matter, as `N` has to be somewhere in that run. That tied 84 copies
(2026-11-11-2121-cp2), 58 of them with 2 to 57 names sharing their bytes, and 51 past such a small copy.

**Kept out:**

- a slot with a still-asm function of another unit between it and `F`'s code bigger than 32 bytes, as that could be real
  code, so the run could be another file's. The small ones in these runs were all one-line copies (`mov eax, [ecx+70h];
  ret`, `lea eax, [ecx+0A4Ch]; ret`), so functions.csv's unit for them doesn't make a gap;
- a name with its bytes also in the run of a file earlier than `F` that nothing else is placed in, as a file still in asm
  could have emitted it first;
- a name another object emits whose first or median real function isn't after `F`'s, and Camera.cpp's runs altogether;
- two names forced into one slot (none were).

**Not evidence:** the order of a file's copies in our object. A matched copy's section index lies between those of its
two matched neighbours in `.text` for 4221 copies and not for 1029 (real functions: 8575 and 1725), and still fails 13%
of the time when exactly one index is free between the neighbours. Vtables and still-asm callers don't help either: of
the still-unnamed copies, only `48b570`, `4b85b0` and `6d0af0` are called from asm, and none is in a vtable.
