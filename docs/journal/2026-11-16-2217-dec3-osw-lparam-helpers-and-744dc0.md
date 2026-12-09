# 2026-11-16: osw.cpp's 747130, 747140 and 744dc0 as free functions (dec3)

**Done:** the three still-asm stubs of osw.cpp match. Each is appended at the end of the file, so nothing already there
moves:

- 747130, `bool sub_747130(UInt32 n) { return n & 0x1000000 ? true : false; }` (FAKEMATCH #2929, as 747150).
- 747140, `UInt32 sub_747140(const Int8 *p) { return (UInt32)p[2] & 0xFF; }` (FAKEMATCH #2929).
- 744dc0, `char __fastcall sub_744DC0(const char *p) { return *p; }` (FAKEMATCH #2950). It's a thiscall getter of an
  unknown class's first byte, and `__fastcall` puts the argument in ecx without inventing the class.

**Learned:** why dec1's forms missed (2026-11-16-2123). For 747130, a ternary to `bool` is the only form tried that
ands `al`; the shift and `!= 0` forms and with `eax`. For 747140, the game builds with `/J`, so a plain `char` is
unsigned: the byte has to be `signed char` for the `movsx`, and the AND
unsigned so cl doesn't fold the pair into `movzx`. In a scratch compile without `/J`, `(UInt32)p[2] & 0xFF` on a
`const char *` matched; the unit didn't. Compile scratch tests with the game's flags (`/J` is in build.py's
`GAME_FLAGS`). Symptom: 2026-11-16-2217.

**Next:** the other thiscall getters (Camera's, Pad's, the audio ones, ColAccel's, script9's, ControllerConfig's) could
take 744dc0's `__fastcall` form until their classes are known, if the maintainer accepts that tag.
