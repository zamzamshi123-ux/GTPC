# 2026-11-20: fi: the three `__forceinline`s in src/ against the maintainer's ruling

**Done.** Checked the maintainer's ruling ("__forceinline should be fixed as long as there's no indication of it being
actually __forceinline") against the three uses on main, measured with try-func and the logging compilers. None has
evidence in Android's text, the RW SDK headers or libGTASA. None has a natural form that gives the same bytes either,
so all three stay tagged, with a comment on each issue. No source changes.

- **`CPopulation::PlaceCouple` (#2536).** libGTASA has it out of line (no DW_TAG_inlined_subroutine, no DW_AT_inline on
  its population.h:207 declaration), and Android has no keyword. crE's cap (symptom 2026-11-20-0138-cl13-scores-*)
  still decides it. cl 13 doesn't score a callee over about cost78 460, and PlaceCouple is 1190. So no keyword,
  linkage, order or call-site shape gets it expanded, and the body written into AddToPopulation would contradict
  Android's call (and 613d60 still has to be emitted).
- **`ScaleAllForced` (#2781, replay.cpp).** libGTASA's matrix.h declares ScaleAll out of line (line 121, only
  declarations in the DWARF), and Android's replay.cpp is empty, so there's no evidence for the keyword. Written out in
  case 5:
  - `for` loops leak their frequency, and the GetSlot calls stay calls (676 bytes).
  - `while` or `do` loops leave the code the same but for case 18's flag-test operand order (1 byte).
  - The cause is the `$T` numbering (new symptom 2026-11-20-2131-a-forced-helper-written-out-*). About 200 variants
    tried: probe terms 0-72, 1-8 probe locals or the sums stored to `VehicleRef`, the scale as a local or not, a second
    scale local, `i` per loop or shared, a reference to the camera matrix, one or no references per loop, and
    declaration placements. All differ: at best 1 byte, or 14 (the `1 - Interpolation` products'
    order) once every GetSlot test is the original's way round.
- **`rwD3D9SetRenderStateInline` (#2462, d3d9rendst.c, VC6).** As `static __inline` or plain `static`, 872 bytes off
  from +4, as #2450's replay predicts for a callee that isn't free. rwl's macro forms are
  recorded on the issue. The SDK headers have no `__forceinline` (rwplcore.h's two helpers are `static __inline`), and
  libGTASA's driver is OpenGL.
- The past-experiment comments (pathfind.cpp:564 (at ea995407e), PedIntelligence.cpp:3365-3384 (at ea995407e),
  StencilShadows.cpp:568 (at ea995407e), d3d9dxttex.c:66 (at ea995407e), baclump.c:1855 (at ea995407e), bameshop.c:1910
  (at ea995407e)) all describe experiments or other compilers' needs. None names a keyword still in the code.

**Next:** for #2781, find what the helper's expansion numbered between the second `$T` pool and tv1621 (32 C2 numbers),
and a written-out statement that numbers the same.
