# Under the precompiled header no definition puts a zero global after the dynamically initialised header constants

Family: data

**Symptom:** the original's `.bss` for a file has a zero global after the header constants that the file works out at
startup, and ours puts it ahead of them. AnimBlendAssociation.cpp's section is b4ea04-b4ea0c: `MIN_HORIZONTAL_ACCEL`
(Camera.h's, written by the file's initialiser at 84bed0) at b4ea04, then `gbInAnimCallback` at b4ea08 (libGTASA's only
variable between AnimBlendAssociation and AnimBlendUpdate, AnimBlendAssociation.cpp:25). The old data row started the
file at b4ea00 with `gbInAnimCallback`, which matched only because both were zeros: b4ea00 is d3d9raster.c's
`VideoMemoryRastersFreeList`.

**Try:** nothing plain gives it. cl 13 under `/Yu` put `gbInAnimCallback` ahead of the header constant in every form
datF tried (#3661): `bool gbInAnimCallback;`, `= false`, defined ahead of the includes, and declared in a
`GTASA_PCH_FILE` header. A zero global goes with the zero-initialised ones, after the plain ones and always ahead of
the dynamically initialised header constants
([11-20-1342](2026-11-20-1342-under-the-precompiled-header-zero-initialised-globals-follow-the-plain-ones-in-definition-order.md)).
`__declspec(selectany)` gives it a COMDAT section of its own, which the data row places at b4ea08, as a tagged
workaround:

```cpp
// FAKEMATCH (#3658): Android's and libGTASA's (AnimBlendAssociation.cpp:25) global, which nothing on PC reads. ...
__declspec(selectany) bool gbInAnimCallback;
```

PC reads it nowhere, so no code tells what it was. Whether the original's file was built some other way (protCheck.cpp's
constants also point at a build without the precompiled header,
[11-21-0057](2026-11-21-0057-protchecks-header-constants-come-out-in-the-originals-order-only-without-the-precompiled-header.md))
is open.

**Six more forms (aud13, #3669):** measured from the one file's object with `try-func.py --keep`, each giving
`gbInAnimCallback` at .bss+0 and `MIN_HORIZONTAL_ACCEL` at +4 (the original has them the other way round): Android's
plain `bool gbInAnimCallback;`, the plain form defined at the end of the file, `= false` at the end of the file,
Camera.h included first, the definition between MemoryMgr.h and Camera.h, and Camera.h included at the end of the
file. So under `/Yu` cl orders a unit's plain zero globals, then its `= 0` ones, then the dynamically initialised
ones, wherever each is defined and whatever the include order. Only a section of its own puts the zero global after:
selectany (as landed), a function static (contradicted by the DWARF, which has a file-level external global) or
another unit (contradicted by its decl_file, AnimBlendAssociation.cpp:25). The file's initialiser (84bed0, `fld
[85c6c8]; fmul [858620]; fstp [b4ea04]; ret`) writes only b4ea04, so b4ea08 isn't a second dynamically initialised
header constant. No natural form was found; the tag stays.

**Resolved (crV):** b4ea04 and its initialiser 84bed0 aren't AnimBlendAssociation.cpp's. They belong to
AnimBlendAssocGroup.cpp, the file before it, which reads Camera.h through Android's ModelInfo.h and BaseModelInfo.h. That
object's whole `.rdata` and `.bss` are the 0.005 at 85c6c8 and `MIN_HORIZONTAL_ACCEL` at b4ea04, and the exe has no other
slot for its initialiser. With the rows moved, AnimBlendAssociation.cpp reads no Camera.h, as in Android's, and Android's
plain `bool gbInAnimCallback;` is its whole `.bss` at b4ea08. The selectany tag (#3658) is gone
([11-21-1223](2026-11-21-1223-header-constant-initialisers-follow-the-units-read-order-and-every-unit-that-reads-camera-h-has-one.md)).
