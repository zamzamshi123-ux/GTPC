# A stand-in can carry a signature the bytes need that its home lacks, so compare the call's pushes and this with the home's declaration before replacing it

Family: calls

**Symptom:** a .cpp declares its own class or prototype in place of a header's (a stand-in), and the 2026-11-24 ruling
counts it as a declaration outside its home. sti (#4078) replaced 66 class stand-ins in Game.cpp, 32 in Main.cpp and
dozens more with their home headers, with the same bytes. But with some homes included, the callers' code changes,
or the call no longer compiles as the exe has it.

**Try:** before replacing a stand-in, check that the home's declaration gives the call the exe makes: the arguments
pushed, `this` or none, the return type the caller uses. Where they differ, the stand-in carries something the bytes
need. Its home would have to change, and that renames a matched symbol, so the stand-in stays, tagged. sti's cases,
all `FAKEMATCH (#4061)` and all re-checked by aud47 (#4081):

- **An argument the home has and the call doesn't push.** Main.cpp's `CShadows` (Main.cpp:55-63) declares
  `RenderStaticShadows()` and `RenderStoredShadows()` with no parameter, as PC's calls push none. Shadows.h takes a
  `bool` (Shadows.h:154-155), and config/matched names Shadows.cpp's definitions
  `?RenderStaticShadows@CShadows@@SAX_N@Z` and `?RenderStoredShadows@...@SAX_N@Z`. Their bodies don't read the bool.
  Main.cpp's calls reach them through its alias rows (config/aliases/Game/Core/Main.csv:94-95).
- **A static the home has as a member.** Renderer.cpp's `class CHeli { public: static void SpecialHeliPreRender(); };`
  (Renderer.cpp:50-52): the call has no object, while Heli.h's is a member (Heli.h:102; Heli.cpp's matched
  `?SpecialHeliPreRender@CHeli@@QAEXXZ`).
- **A declaration the precompiled header hid.** TexturePool.cpp's `extern "C" LPDIRECT3DDEVICE9 _RwD3DDevice;`
  (TexturePool.cpp:8-11 (at 9dc06b1e8)). See
  [11-24-1405 (d3d9.h)](2026-11-24-1405-the-directx-9-sdks-d3d9-h-goes-in-by-relative-path-and-replaces-copied-d3d-defines-and-vtable-stand-ins-ahead-of-initguid-h-and-of-rwcore-h.md).

A stand-in can also be there because its home lacks a member. TaskPolice.cpp had a template `CTaskComplexSeekEntity`
stand-in because TaskSeekEntity.h had no `AchievedSeekEntity()`. aud47 added Android's in-class getter to the header
(TaskSeekEntity.h:178, Android's TaskSeekEntity.h has it too) and included the header, as Android's TaskPolice.cpp does
(TaskPolice.cpp:35). Whole-file try-func had 0 failed, and every fragile function kept.

Where the difference is one the bytes can't see, the home wins and the caller follows the definition; see
[11-24-1405 (a copy's signature)](2026-11-24-1405-a-declaration-copys-signature-can-disagree-with-its-definition-unseen-so-the-home-takes-the-definitions-and-a-callers-local-may-need-its-type.md).
A stand-in that also holds an inline body has the count problem of any body moved home: Heli.h's
`GetNumberOfHeliSearchLights` and TaskAttack.h's `CTaskSimpleFight::Shutdown` each break Camera 51a740 in the class,
so both bodies stay in the .cpp, tagged (Main.cpp:85-90 (at 9dc06b1e8), Game.cpp:120 (at 9dc06b1e8)).
