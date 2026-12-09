# PC's 8-bit text and RwRGBA brace-inits compile in Android's files through templates, a body-only struct and a sed'ed symlink tree

Family: tools

**Symptom:** in a splice sweep, our calls pass `char *` where Android's text functions take `GxtChar *`, our
`RwRGBA x = {r, g, b, a};` doesn't compile as Android's `RwRGBA` has a user-provided constructor, or our 8-bit text
functions' own bodies (font.cpp, messages.cpp) don't compile in Android's 16-bit files. Plain overloads or a
prelude-wide struct make Android's own later code ambiguous or change it.

**Try:**

- **`char *` overloads as templates with the 16-bit function's symbol** (p3b, `kit/add3.in`). The class is viewed as a
  derived template that adds a templated `char *` overload declared with an asm label, so the call stays a call to
  the same symbol on its row and column:

  ```cpp
  class CFont; class CMessages; class CRect;  // templates below: a file without font.h/messages.h never instantiates them
  template <class B> struct PC_CFontViewT : B {
      using B::PrintString; template <class PC_T = void> static void PrintString(float, float, const char *) __asm__("_ZN5CFont11PrintStringEffPt");
  ```

  The overload has to be a template: a template loses a tie, so `TheText.Get`'s `PC_GxtStr`, which converts to both
  pointer types, still picks Android's `GxtChar *` overload in Android's own later calls. The view has to be a
  template over a forward declaration, as not every Android file includes font.h, messages.h or Frontend.h (the same
  for `template <class B> struct PC_MenuViewT : B { bool8 DisplayingMap; };`).
- **A body-only RwRGBA** (p3c, `prelude3b-c.h` and `kit/post3b-c.h`): for the listed `PRELUDE_FN_`s only,
  `struct PC_RwRGBAInit : RwRGBA` with `__attribute__((nodebug, always_inline))` constructors (none, from an `RwRGBA`,
  and `(r, g, b, a)`) and `#define RwRGBA PC_RwRGBAInit`, which the postlude `#undef`s. The inlined constructor leaves
  no inlined record and its code keeps the declaration's row. +4 comparable (HeatHazeFX, CFallingGlassPane::Update,
  CSkidmarks::Render, VolumetricCloudsRender). Where an SDK macro takes the colour's address (CreateSkinnedClump's
  `RpMaterialSetColor(..., &white)`), a plain `PC_RwRGBA` struct and a redefinition of the macro with a cast, between
  `#pragma push_macro("RpMaterialSetColor")` and the postlude's `pop_macro`, gives Android's macro back after our body.
- **8-bit text function bodies** (dwt3, #3530): a symlink tree of the worktree (`config`, `tools` and the rest
  linked) whose `src/Game/Renderer/font.cpp` and `src/Game/Text/messages.cpp` are real copies with `char` sed'ed to
  `GxtChar`, and the sweeps run from it. It needs no prelude change, and it took the comparable functions there from
  31 to 42. ClearThisBigPrint (69ebe0) was compared that way, and its locals now equal libGTASA's (#3530);
  ClearThisPrint still didn't compile there (a call one argument short of Android's nine).
