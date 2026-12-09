# cl 13's block weight counts constants and memory locals as ranges

Family: locals

**Symptom:** cl 13's priority pass (`10725dc4`, symptom 2026-11-18-0903) weighs a block by the number of class-0
ranges it refers to, and a draft needs one more of them in a block without any more code. It isn't clear what can be
one.

**Try:** log each referred range's name in the block hook (the `node` line's name routine: `[range]` the symbol, its
`+8` if set, then `[sym]` through `1077c653`, or `tv<+1Ch>`), and match the `tv0` ones with the function's `constants`
lines (a constant's `id` is its range's). On 6513a0 (hd37, 2026-11-18) a block's ranges were every integer-class range
an IL operand in it names, whatever its reference weighs:
- the register candidates;
- the constant temporaries, which all print `tv0`: the 0 of each `m_pMat` null test (refs 0), the exception state's 4
  (`mov [esp + 2A8h], ebx`, refs 1), the anim-id constants of a compare chain (refs 0);
- memory locals, such as a scalar-replaced CVector's piece (`vecOffset.z = p->z`, refs 0).

Not there: a virtual call's `this` and vtable temporaries and the integer copy of a float (`mov ecx, [eax + 8]; mov
[esp + 48h], ecx`), which are made after colouring. A select arm written as `$T = m_pMat + 30h` has only its two
ranges, as the offset folds into the address. So a block gains a range with no code only from a constant used as an
immediate or a memory local named in an instruction it already has, and every range added to a block takes a point
from each range living through it unreferred to.

Float constants never count. 1.0f, PI and 0.0f get constant temporaries (`constants`, kind 7), but no block refers
to them, even where one is stored as an immediate (`fXBlend = 1.0f` is `mov dword ptr [esp + X], 3F800000h`). An
integer store of the same bytes does count: on 6513a0, `*(int *)&fZBlend = 0;` for `fZBlend = 0.0f;` in a case with
one range gave pAnim +4 with the same code (hd38, 2026-11-18). That's an invented spelling, so it needs a FAKEMATCH
tag. A memory-to-memory copy written as integers (`*(int *)&a = *(int *)&b`) and an address written as an integer
sum (`(T *)((int)p + 4)`, which the front end folds) add nothing.
