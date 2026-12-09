# 2026-11-23: #3741 (mod) the source compiled by a modern clang

**Job:** #3741's first step: a compile-only mode with a modern compiler, for debugging and modding; fix what modern
compilers refuse in `src/` without changing a byte of the matching build; document it. clang 21.1.8 was the only modern
compiler here (no MSVC, no lld-link).

**Done.**
- `tools/modern.py` (in tools/README.md's build group): compiles every `.cpp` and `.c` of `src/` with clang,
  `--target=i686-pc-windows-msvc -fms-extensions -fms-compatibility -fms-compatibility-version=19.40`, against
  build.py's include folders and VC7's INCLUDE order (`vc7.SYSTEM_INCLUDES`, taken out of `vc7.env()` so both use one
  list), and writes `build/modern/report.tsv` (compiles, warnings, errors per file). It takes 8 s for all 467 files.
  `--show` prints the command lines. ide/README.md has the flags and why, the clang-cl command line, and what a full
  modern link still needs.
- Counts (clang 21.1.8): with nothing fixed, 385 of 467 compile (69 of the 82 others stop at VC7's `XSTRING`, from
  `<vector>` in PedAttractor.h). With `modern.py`'s copy of `XSTRING` (a `typename`), 454. With the source fixes and
  narrowing made a warning, 467: 365 with no warnings, 102 with warnings.
- Source fixes, the matching build's bytes unchanged (gates below): `nvc` declared in Entity.cpp, RpAnimBlend.h
  included in TaskAnims.cpp and PedFight.cpp (and the `bool, CAnimBlendHierarchy *` overload declared in
  TaskAnims.cpp, which RpAnimBlend.h hasn't got yet), `<string.h>` in batextur.c and baworld.c, baworobj.h in
  baworld.c, `_rwD3D9RenderStateVertexAlphaEnable` declared in nodeD3D9AtomicAllInOne.c,
  nodeD3D9WorldSectorAllInOne.c and skind3d9.c (as `RwBool`, d3d9rendst.c's, which is what the implicit declaration
  was), `RwImageStreamGetSize` returning `RwInt32` as rwcore.h and Android's baimage.cpp have it, ModelInfo.cpp's
  include spelled `2DEffect.h` as the file is. osw.cpp's two `mov eax, offset label` are `lea eax, label` under
  `#if defined(__clang__)`, cl 13's text in the `#else`.

**Learned.**
- cl 13 finds a function that's only declared as a `friend` (`nvc` in CustomBuildingDNPipeline.h,
  `RpAnimBlendClumpGetAssociation` in AnimBlendClumpData.h): modern compilers don't, as neither has an argument of the
  class. That and an include's case were the only C++ errors of our own text besides narrowing.
- clang refuses an implicit function declaration in C since clang 16; VC6 took them, and five RenderWare files had
  them. A prototype gives VC6 the same code here (the gates say so), memset and memcpy included.
- Narrowing in braces (skeleton.cpp's byte tables of `rsNULL` and `rsF1`..., clouds.cpp's `RwRGBA` of `int32`s,
  garages.cpp's `case -2` on a `uint32` switch) is an error to clang and clang-cl, a warning to MSVC 2022 (C4838,
  C4305). Casting it away would change the forms of accepted functions, which other agents' FAKEMATCH work is on, so
  `modern.py` passes `-Wno-error=c++11-narrowing` instead and it's counted as warnings.
- clang can't read RenderWare's `__asm FLD DWord Ptr[x]` in rwplcore.h; `-DNOASM`, the SDK's own switch, gives its C
  form. The other `__asm` blocks of `src/` compile, but clang leaves `offset label` an undefined `__MSASMLABEL_.N__label`
  symbol (a link would fail on it); `lea eax, label` is the same address.
- The nix `clang` is a cc-wrapper that adds `-fPIC`, which the Windows target refuses: `modern.py` runs the binary
  `clang --version`'s InstalledDir names.
- With `-fno-threadsafe-statics -fno-sized-deallocation -fno-exceptions`, every CRT name the 467 objects need is in
  VC7's LIBCMT.LIB (checked with llvm-nm), so a modern link can use the libraries link7.py does. `-fno-rtti` is cl
  13's default (clang wrote `??_R` descriptors without it).
- Names (llvm-nm, each file's cl 13 object of the matching build against clang's): cl's define 43,817, clang's 43,869;
  3,140 of cl's aren't in clang's: 2,039 `__real@` constants, 339 `??_C@` strings, 289 `??_H` vector constructor
  iterators, 70 deleting destructors and 399 inline copies (`_fabsf` in 74 objects). That's what a modern link has to
  account for where asm/ refers to them.

**Next** (#3741): a linker path, once lld-link or MSVC's link can be tried: link7.py --nonmatching's object list with
`build/modern/obj/` in place of cl's objects; then the names clang gives differently from cl 13.
