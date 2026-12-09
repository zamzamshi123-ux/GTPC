# cl writes out every inline a unit calls, so an inline the original has no copy of was never called there

Family: calls

**Symptom:** under `link7.py --emulate-order`, a function LINK keeps that no object of the original has (lnk4's
"functions the original hasn't"): an inline function or a `static inline` helper, 0x10 to 0x30 bytes, at the end of
its object's run, with nothing calling it. cl 13 at `/O2` writes out every inline function a unit calls, whether
every call was inlined or not: in-class or not, a member or free, `static`, `__forceinline`, a template's instance, a
local class's member, an inline only another inline calls, one from the precompiled header (`CTimer`'s accessors), all
come out as COMDATs (lnk5's scratch units); one nothing calls doesn't. ld never placed them, so they cost nothing
there, but LINK's `/OPT:NOREF` keeps the first object's copy. The original's copies of the inlines its units did call
are there too, at the end of the first object that calls each (`CModelInfo::GetModelInfo` at 403da0, called by
nothing). So an inline with no copy in the original was never called by any of its units, whatever bytes its body
gives: the call site had the body written out, a macro, or another function.

**Try:** list them with lnk5's way (each `.text` COMDAT LINK keeps, from the first object in link7's order that has
it, whose section the reference link left `.unused` and whose name no placed section has), then check the original's
`.text` for the body's bytes (relocations masked) in case a copy is there under another name. Replace the call with
the form the file's other code or Android's text has: Camera.cpp's `CMaths::Clamp` is its own `CLAMP` macro, which
Android's Camera.cpp has; carctrl.cpp's boat steering is two tests (Android's `MAX` and `MIN` compare the other way).
An invented inline helper (a FAKEMATCH) is ruled out as a function by this, which its cleanup issue should be told.
The 20 found on 73a51dc49 are in lnk5's journal entry.

**Limits** (unc, #3901): a plain `static` function, not declared `inline`, that cl inlines at every call is written out
too (a scratch unit's `static float H(float)`), so only a macro or the body at the call leaves nothing. The proof is by
name: an inline the unit called under a name the original has a copy of (another object's, which LINK kept) leaves only
a duplicate COMDAT, so it says nothing against calling that one. Bodies that differ only in brackets compile to the same
copy (`CosTabelUnbracketed` is 4a1360's `CMaths::CosTabel`, `DotProductUnbracketed` is 40fdb0's `DotProduct`), so a
missing `static` helper rules out the helper, not a call of the real function against another header's body. Before
taking a missing copy as proof, check that every game function of the original's `.text` is matched (all are, on
cba3f7108): a copy compiled from other text would otherwise hide among the asm.
