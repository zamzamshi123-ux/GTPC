# cl 13 emits a function after the file's others when it waits for a callee or an inline

Family: tools

**Symptom:** a file's functions come out of cl 13's object (its section table, which is LINK 7.0's order) in another
order than they're defined in, so putting the definitions in the original's address order doesn't give the original's
order (#3750, `link7.py --compare`). AnimBlendAssocGroup.cpp, defined in Android's order (ctor, dtor, strcmpIgnoringDigits,
GetModelFromName, the four CreateAssociations, InitEmptyAssociations, DestroyAssociations, GetAnimation, CopyAnimation,
GetAnimationId), comes out as ctor, strcmpIgnoringDigits, GetModelFromName, InitEmptyAssociations, DestroyAssociations,
GetAnimation(uint32), CopyAnimation(uint32), then dtor, the CreateAssociations, GetAnimation(const char *),
CopyAnimation(const char *) and GetAnimationId. What cl does, read off /Zd compiles (`try-func.py SOURCE --flags /Zd
--keep DIR`, whose COFF `.bf` records give each function's line) with definitions moved:

- In definition order, a function is compiled (and emitted) at once unless it calls, inlined or not, a function of the
  file that isn't compiled yet: one defined below it, or one that is itself waiting. Moving DestroyAssociations above the
  dtor puts the dtor right after it.
- Some functions wait for something no definition order gives: CRestart::Initialise in restart.cpp, which calls nothing
  of its file, comes out after the file's others while it has its `CVector(0.0f, 0.0f, 0.0f)` stores, and at once with
  them taken out; GetAnimation(const char *) comes out at once with `GetAnimHashKey()` replaced by
  `GetAnimHierarchy()`, whose copy the object has ahead of the file's functions. They wait for a header inline, and then
  the whole file comes out in the original's order: so the original's headers or file had that inline ready first (Restart's
  comment says the original's file has an initialiser from Camera.h this one lacks). That's a header or inline-copy
  difference (docs/decompiling.md#linking-with-link-70, kind 2), not an order one.
- The waiting functions come out after all the others, in passes over them in definition order: each pass emits those
  whose callees are all compiled by then (Shadows.cpp's 20 come out in five such passes).

**Try:** model it before moving anything, and let the compile decide. For #3750 (ord), each file was tried in address
order and then in an order chosen with that model (fitted to the file's current object: which functions wait on their
own, which calls found by name are real), and an order was kept only if `try-func.py SOURCE` still matched every
function and the object came out closer to the addresses. A function that waits on its own can still be put in place by
making its callers wait too: AEPedAudioEntity.cpp and ClothesBuilder.cpp stayed at 2 out of place in address order and
came out in the original's order only with the model's order. A move that goes past a name it needs (a mid-file
`#include`, `#define`, constant or prototype-less free function) doesn't compile, and a callee moved above its caller can
change the caller's code (batextur.c's VC6 functions, Automobile.cpp: try-func fails), so those orders were dropped. A
move that renumbers a function's static guards (`?$S17@?1??DrawSuccessFailedMessage@CHud@@...`, which config/ names)
stops build.py before the link (`isn't in a data section`) though try-func passes: hud.cpp was left as it was.
