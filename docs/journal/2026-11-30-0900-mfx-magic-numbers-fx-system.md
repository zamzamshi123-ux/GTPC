# 2026-11-30: (mfx) magic numbers: the fx system (#4514, part of #4452)

## Done

- `fxMem.h`: `FX_MEM_ALIGN` (4), the alignment of 67 `GetMem` calls (fxInfo.h's 32 operator news, fxInfo.cpp's key
  arrays, fxLoad, fxSystem, fxEmitter), and `FX_MEM_POOL_SIZE` (1 MB).
- `fxInterp.h`: the fixed-point scales the loaders store values in. `FX_FIXED_SCALE` (256: times, U255 keys, the cull
  distance, the const time), `FX_KEY32_SCALE` (1000) and `FX_KEY255_SCALE` (128). FX_DIV256 is unchanged.
- `fxPrim.h`: `FX_NUM_BLEND_FUNCTIONS` (11), `FX_NUM_MATRIX_VALUES` (12), `FX_MATRIX_SCALE` (32767, FX_DIV32767 reads
  it), and Load's texture names `FX_MAX_PRIMS` (8) x `FX_NUM_PRIM_TEXTURES` (4).
- `fxEmitter.h`: FxEmitterPrt_c's packed values (255ths, percent, m_zRot's none) and the LOD scale (64, FX_DIV64).
  The vertex batch flushes at `TEMPBUFFERVERTSIZE - 3` (Sprite.h's, was 2045).
- `fxSystem.h`: `FX_NUM_FRUSTUM_PLANES` (4), the rate and time multipliers' 1000ths, the low and medium quality's
  particle skips and rate multipliers, `FX_BOUNDING_BOX_EXTENT`, and AddParticle's usual `FX_NO_ZROT` (-1.0f),
  `FX_LIGHT_MULT_FULL` (1.2f) and `FX_LIGHT_MULT_LIMIT` (0.6f).
- `fxInfo.h`: `FX_INFO_RENDER_GROUP2` (0x8000) and `FX_INFO_MAX_ATTRIBS` (16, GetValue's 28 `values[]`).
- `fxUtils.h`: `FX_LINE_LENGTH` (256): fxLoad's 10 line buffers and 116 ReadLine calls.

About 325 literals, all names invented and marked `// real name unknown`: Android has the literals.

## Left

- fxLoad's file versions (`version > 101`, `>= 106`, `>= 0.7`, ...): each is a format revision, read as written.
- `values[n]` and `textureInfo[n]` indices, each info's attribute counts, the colour clamps and conversions
  (`255.0f`), the degree conversions, `RotateVecIntoVec`'s test vector, `g_numTris >= 4095`, and the
  `(rand() % 10000) * 0.0001f` random fractions.
- fx.cpp (Fx_c's effects): a separate PR.
- Other owners' AddParticle calls with `-1.0f, 1.2f, 0.6f`: Fire.cpp (after its own PR), Ped.cpp, Vehicle.cpp,
  Automobile.cpp, Planes.cpp, Floater.cpp, Object.cpp, BreakObject.cpp, watercannon.cpp, weather.cpp, TaskPlayer.cpp,
  ProjectileInfo.cpp, Weapon.cpp and Init_overlay.cpp.
