# A header inline waits on a precompiled one by the unit's IL offset gap, not because its header is the first with bodies, so measure the gap before moving an include

Family: tools

**Symptom:** a unit's function is held to the end because it inlines a header inline, such as Placeable.h's
`CPlaceable::GetHeading`, that calls a precompiled inline. The comments and notes say that the header was "the first
header with inline bodies the unit parses itself", and that an include move frees the function because the header
stops being first. rdr's #4205 said that of Radar.cpp. aud88's audit of #4205 found it false. A clang AST of Radar.cpp
on 2443d7f7d has inline bodies ahead of Placeable.h: windows.h's (through controllerconfig.h), the
`CControllerConfig` and `CControllerConfigManager` constructors, `GETTIMEINMILLISECONDS`, `CMenuManager::IsField5cSet`
and `~CHudColours`. #4206 rewrote the comment (main's Radar.cpp:5-12). The rule is the offset gap of
[11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md).
The header inline waits while the unit's own IL ahead of it is shorter than the `.pch` offset of the precompiled inline
it reaches. Where the header comes in the parse order doesn't matter in itself.

**Try:** measure the gap from the files before trying an include move. pcw's `waits.py` (zsrv's scratch
`~/.cache/gtasa-pc/fm/pcw/kit/waits.py PCH UNITDIR`) does that:
- **The `.pch` side.** Our `.pch` (build/pch/f1feaef49ed1db43.pch) has 417 bodies. Each body is the `4f 23 0a` block
  ahead of `0d 80 ff ff 53 53 26 <fn>`, and its `26 <n>` references are its callees. That is pch5's count.
- **The unit side.** The held function's offset is taken from il-dump `--keep`'s `ex`.
- **What an include move can change.** For a function defined in the `.cpp`, all of the unit's own headers come ahead
  of it whatever their order. So a move changes its offset only by IL that depends on the order.

pcw's measurements, on 60fc4a29b (`offprobe.py`: one include moved, then the `ex` offsets, then the file restored):

| unit | held function | waits on (`.pch`) | gap (bytes) | include moves probed | result |
|-|-|-|-|-|-|
| AnimManager | GetAnimation(uint) | GetHashKey | 2057 | all 13 to the end: `ex` identical (55426), offset 0x7f5f in every trial | 1 of 32, no lever |
| Timer | UpdateVariables | `CMaths::Min`, through SetTimeStep | 7104 | all 4: `ex` identical. The unit's whole own IL is 7939 bytes, so even the end of the file is short | 1 of 16, no lever |
| font | PrintChar | `CRect(float,float,float,float)` | 19458 | 14: at most +218 (script.h last). Frontend.h last loses 1764 | 1 of 49, no lever |
| loadingscreen | RenderSplash | `CRect(float,float,float,float)` | 15863 | 11: at most +1704, and only by moving Camera.h or AudioEngine.h after `<windows.h>`, which changes the macros under them | 2 of 18, no lever |
| AECollisionAudioEntity | ReportWaterSplash(CPhysical*) | none: gap 0. It waits on `CVector::Magnitude`'s late copy | - | Ped.h, Camera.h, Entity.h and Physical.h last | still 1 of 19 |
| StencilShadows | GetStencilShadowDistSq, twice | TransformIntoWorldSpace's `CVector(const RwV3d&)`, then Magnitude's copy | 5009, then - | 14 headers that bring in Placeable.h, last | TransformIntoWorldSpace freed, still 2 of 27 |

- A gap of a few hundred bytes can be closed by one header's inline bodies, and Radar's was. rdr's probes (zsrv's
  scratch `fm/rdr/kit/incprobe.py`) put Placeable.h later in Radar.cpp's parse in several ways. Pad.h alone moved after
  hud_colour.h frees `GetHeading` and `GetPosition`, and so CalculateCachedSinCos comes out in place at 583670 (#4205).
  The same goes for moving Camera.h and Entity.h after Pad.h, after World.h, after script.h, or to the end. Moved after
  Game.h, they leave it held. Camera.h alone after Pad.h leaves it held too, because Entity.h still brings Placeable.h
  in ahead. So Pad.h's CPad bodies are enough IL, and Game.h's aren't.
- StencilShadows shows the gap closing without freeing anything. With Sprite.h, Camera.h, Entity.h and the collision,
  pool, world and vehicle headers moved last, `CPlaceable::TransformIntoWorldSpace` goes from `ex` 0x20da to 0x3977.
  That is past `CVector(const RwV3d&)`'s `.pch` offset, and its copy moves from #165 to #37. Both
  GetStencilShadowDistSq still wait, on Magnitude
  ([Magnitude's hold](2026-11-26-1812-the-original-held-cvector-magnitude-too-its-only-copy-4082c0-is-late-in-streamings-run-so-freeing-it-would-misplace-its-110-callers.md)).
  The original's StencilShadows run has no copy of TransformIntoWorldSpace (5334f0 is outside it), so that move isn't
  backed either.

**Corrections in place** (aud88, #4206): the
[include-order file](2026-11-26-1438-a-units-header-inline-copies-inside-its-own-run-give-the-originals-include-order-and-androids-include-lists-dont.md)
and [the copies-and-guards file](2026-11-26-1001-the-originals-inline-copies-and-function-static-guards-show-its-emission-passes-where-link7-scores-neither.md)
now state gamelogic.cpp's hold as this gap. Main's gamelogic.cpp:2-8 still says "the first header with inline bodies
the file parses itself". That comment needs the same fix as Radar.cpp's, with the same bytes.

Kits: `fm/pcw/kit` (waits.py, exfn.py, dump.sh, offprobe.py, incprobe.py, probe.sh), `fm/rdr/kit`, `fm/aud88/kit`.
