# A forward declaration of a static just before its first user is a plain declaration order when libGTASA defines the static above its user and Android declares every static in its header

Family: order

**Symptom:** a payment or a fix puts a static function's prototype somewhere the evidence doesn't obviously back,
such as just before its first user in the middle of the file. You need to know whether that's an invented form to tag
or a plain declaration order. rwm (#4103) paid batextur.c's count this way. `TextureDefaultFind` and
`TextureRasterDefaultBuildMipmaps` are declared right before `_rwTextureOpen`, which installs them (batextur.c:596-602),
instead of at the top of the file.

**Try:** ask what each binary can say about the prototype, as aud53 did (#4107).

- **libGTASA:** the statics' definition lines, from their DWARF `DW_AT_decl_line`. In libGTASA's batextur.cpp,
  `TextureRasterDefaultBuildMipmaps` is at 949 and `TextureDefaultFind` at 1216, both above `_rwTextureOpen` at
  3497. A function defined above its user needs no prototype, so the mobile file had none, and libGTASA has nothing to
  say about where PC's goes.
- **Android's text:** Android's batextur.h declares both (its lines 91 and 97), but it declares every static in the
  file. That's the decompilation's habit, not a copy of the original's header.
- **PC's exe:** both functions come after `_rwTextureOpen`, so PC's file needed a prototype somewhere, but nothing
  shows where. deps/rw36 has no SDK `.c` file to show the SDK's style.

When all three are silent, the placement is a declaration order, which the 2026-11-24 ruling (CONTRIBUTING.md)
accepts with no tag. A forward declaration just before its first user is something a reader follows without help. The
comment only has to give the reason honestly: with the prototypes at the top, `_rwTextureOpen` (7f3ea0) differs by
one byte at +0xd2, the ecx/edx swap in a `lea`, which aud53 measured again. Before calling a placement unbacked,
check that some binary could have shown it.
