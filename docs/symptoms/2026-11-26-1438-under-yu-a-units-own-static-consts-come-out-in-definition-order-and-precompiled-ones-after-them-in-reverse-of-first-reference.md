# Under /Yu a unit's own static consts come out in definition order, and precompiled ones after them in reverse of first reference

Family: data

**Symptom:** a unit's `.rdata` copies of header static consts (aggregates or floats) come out in another order than the
original's, and moving definitions or reads doesn't seem to follow any rule. script9.cpp's COLMISSION pair is the
known case: #4010's probe reads the tube's colour from COLMISSIONTORUS so that the copies at 85a32f and 85a333 swap
([11-26-0033](2026-11-26-0033-a-column-fit-can-prove-androids-text-is-the-originals-so-an-rdata-order-that-needs-another-read-is-the-precompiled-headers-not-the-sources.md),
main's script9.cpp:569).

**Try:** sort the constants into the ones the unit parses itself and the ones its `.pch` holds. s9p measured scratch
units under build.py's `/O2 /Gy /GX /MT /J` (`fm/s9p/t1`, `run2.sh TAG unit PCHHEADER|none`):

- **Constants the unit parses itself** (its own text, or a header that isn't precompiled) come out in definition order,
  with or without `/Yu`, and with an unrelated `.pch` too. The order they are read in doesn't matter.
- **Constants resident in the `.pch`** come out after all of those, in reverse of the unit's own first IL reference:
  reads 1, 2, 3, 4 give 4, 3, 2, 1. Call arguments are referenced right to left, so a call's arguments come out in source
  order. These don't matter: definition order inside the header, the header's place in the `.pch`, references from
  precompiled inline bodies (used or not) and `sizeof`. Any of the unit's own IL ahead of the read counts, including an
  unused inline body in a header the unit parses, and such an inline also emits its copy in every unit that parses it.
- **On the `.bss` side**, a `.pch`-resident constant with a dynamic initialiser isn't emitted at all in a unit that
  doesn't reference it, and referenced ones come out in first-reference order. Without `/Yu` every one is emitted. That
  fits handlingMgr.h and Camera.h not being precompiled: 230 units carry their initialisers.

**The #4010 explanation** (posted on #4010). In the original, the four COLMISSION definitions weren't in script9.cpp's
precompiled text. The unit parsed them itself, after Camera.h's and handlingMgr.h's constants, while specialfx.h
itself (with `CSpecialFX::TriggerCameraFlash`) was precompiled. Android's plain text, with all four tube reads from
COLMISSIONTUBE, then gives the whole exe byte for byte. s9p showed it with a scratch build (A2): specialfx.h stays
precompiled, its four definitions (main's specialfx.h:167-170) move to a scratch non-precompiled header included last
by script4, script9, Radar and Shadows, and script9.cpp takes Android's text with no probe. Only AEPedSpeech's 4e4840
then differed, by 4 bytes, as the `.pch` lost 4 symbols and -4 is 4e4840's only gap. With one scratch extern in
specialfx.h (net -3) build.py matched. A1, building every unit with precompiled.h minus specialfx.h, got script9's
`.rdata` right but moved specialfx.cpp's `.bss` (SnapShotFrames and bSnapShotActive from 17 and 18 to 24 and 25, the
TriggerCameraFlash statics), Radar's and Shadows' constants, CustomCarEnvMapPipeline's literals and the count-fragile
Camera 518500, 51a740 and 51b850, Stats 55a780, PedGroup 5f8180 and Events' ComputeDeathAnim: 749 bytes.

Neither landed. libGTASA puts the four definitions in specialfx.h in all 47 CUs that have them (libGTASA's
specialfx.h:176-179), with CSpecialFX in the same file, so a separate header is a declaration outside its DWARF home,
and A2's -4 needs a payment too. The maintainer's 10:29Z test (#3296 Q5) had already shown that script9.cpp without the
precompiled header fails on `.bss`. The way out left is a tools-side one, the maintainer's: build script9.cpp alone
against precompiled.h minus specialfx.h, which gives the original's bytes. #4010's probe stays until then.
