# 2026-11-17: the last three ecx stubs of Matrix.cpp, StencilShadows.cpp and ColAccel.cpp (stb)

**Done:** 59b890, 70f990 and 5b2ab0, which dec7 left in asm (#2980), match. The full build still matches; each sits next
to its neighbours by address.

- 59b890 (Matrix.cpp, ahead of CMatrix::CheckIntegrity) and 70f990 (StencilShadows.cpp, after sub_70F950), both
  `mov eax, ecx; ret`: `void *__fastcall sub_XXXXXX(void *p) { return p; }`, the form #2952 got accepted for ecx-only
  copies of an unknown class (FAKEMATCH #3016 and #2925, StencilShadows.cpp's placeholder-stub issue).
- 5b2ab0 is `??0CColAccelItem@@QAE@XZ`, CColAccelItem's implicit constructor. The class is backed (libGTASA's DWARF
  has it with its implicit constructor; Android's ColAccel.h declares it), so it takes no tag; what emits it is tagged
  (FAKEMATCH #3017): an unused file static `static CColAccelItem unusedColAccelItem;`, which as #2700 found emits the
  inline constructor's copy but no initialiser. Android's startCache constructs them with `new[]`; PC's doesn't.

**Learned:** nothing new: #2700's unused-static rule carries over to an implicit constructor, and ColAccel.cpp has no
function statics, so the two `_$E` numbers the deleted initialiser uses up rename nothing.

**Next:** a backed form for 5b2ab0 (the use PC compiled out of startCache) would replace the static.
