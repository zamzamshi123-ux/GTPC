# 2026-12-02: Windows Vulkan's SPIR-V for every flag set the renderer can ask for, packed (rv13, #4728)

Follow-up of rv7's #4724/#4729 (the clang-built Windows exe's Vulkan, SPIR-V compiled on the host, the user's ruling
of 2026-12-01). Its table was made from 80 flag sets recorded over a few runs, widened by `expand()` to 464 sets
(713 modules, 3,712 KiB): a set no run had met got no shader.

**Done:**

- **`vkspirv.py`'s `reachable()`**: the flag sets derived from what sets each `SHADERFLAG_*` in the port, instead of
  runs. The whole space EmuShader's state logic allows is far too big (a sample of 19,000 sets alone made 15,500
  different vertex modules: the uniforms of both stages are one block, so a pixel-side flag changes the vertex module
  too), but most flags have no setter on PC:
  - never set: ALPHAMODULATE, ENVMAP, REFLECTION, RENDERSPHERE, COLOR2 (nothing calls `emu_EnableAlphaModulate`,
    `emu_SetEnvMap`, `emu_SetRenderingSphere`, `emu_SetSecondVertexColor`), BACKLIGHT (`GetMobileEffectSetting()` is
    0), CAMERANORMALS (`rwRASTERCAMERANORMALS` is 0), ENHANCEDDETAIL, DETAILTEXTURE, WATER, GAMMA (no setter),
    TEXCOORDFIXED (`RwHackNoCompressedTexCoords` stays 1, so every texture coordinate is a float) and
    TEXCOORDPROJECTED (every texture coordinate has two components);
  - GLOBALCOLOR and BYTENORMALS are read by no source (checked over every set: the same keys with and without them),
    so they're `NEUTRAL`, masked in `--check`/`--merge`;
  - the pipelines' flags (`PIPELINES`): none, the bone weights (skin2), matfx's env maps and UV transform
    (`PCENVMAP`, `PCENVMAP2`, `TEXMATRIX`, alone or together), the cars' specular light with or without an env map,
    the buildings' env map;
  - with each, the scene's: texture or none, alpha test, fog, and unlit (with `PCMATERIALCOLOR` or not:
    `_rxOpenGLRenderMeshPC` sets it only unlit) or lit with the vertex colour / colour material emissive / ambient
    under 0 to 7 directional lights (pDirect and pExtraDirectionals[6]).
  **2,288 sets, 2,857 SPIR-V modules** (16.4 MiB unoptimized, as the Linux runtime's shaderc makes them). All 80
  recorded sets are in it, so `port/windows/renderer/vulkan-shaders.txt` is now empty: it's for sets a run meets
  outside the model (`--merge`), each a gap to fix in `reachable()`.
- **The table's size**: the modules repeat each other's declarations and functions at any distance, which zlib's
  32 KiB window mostly misses (2.8 MiB whole); `pack()`, an LZ77 over whole words with the whole stream as its window
  (`RQVKGLSL.h` describes the tokens), packs them into **754 KiB** in about 10 s of Python, checked by unpacking, and
  the C++ file is only rewritten when the modules change (a `.sha256` beside it). `RQVKDevice.cpp` unpacks the stream
  once at the first lookup (16 MiB in memory). The exe is 9.1 MB with Vulkan, against 12.1 MB with rv7's smaller
  table. glslc's `-O` isn't used (its frames weren't compared, and the Linux build makes unoptimized SPIR-V).
- **A missing set** still skips its draws, logged once per flag set with the stage and key (and kept in
  `vulkan\missing-shaders.txt`); the message now points at `reachable()`.

**Verified** (the clang exe from `modern.py --link` with the scene hook applied, under wine 11 on lavapipe through
`VK_DRIVER_FILES`, the registry's `Renderer` at `vulkan`, side-by-side.py's windows recipe with `$GTASA_PORT_LOG`):

- every scene of side-by-side.py, lx43's new ones too (#4785): the grove ones (noon, evening, night, fog, rain, HUD),
  car-close, skyline, the three shadow scenes, the menu, the env map scenes (cop car, casino, Flamingo), the
  restaurant's dual pass, the Four Dragons, underwater and the ten fx-* post effects, plus a free run (playtest.py's new game with the intro: the dialog, the menus, the intro cutscene, then walking and riding the bike through the streets with traffic and peds, a tunnel);
  `no precompiled SPIR-V` was never logged.

**Left:** real GPUs and Windows itself (#4689/#4732); missions' effects beyond the scenes' are covered by the model
rather than by a run.
