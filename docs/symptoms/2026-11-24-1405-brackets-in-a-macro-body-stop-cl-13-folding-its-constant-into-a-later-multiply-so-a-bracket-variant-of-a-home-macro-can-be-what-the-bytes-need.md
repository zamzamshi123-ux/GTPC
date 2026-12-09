# Brackets in a macro body stop cl 13 folding its constant into a later multiply, so a bracket variant of a home macro can be what the bytes need

Family: floats

**Symptom:** a file defines its own copy of a header macro (`#undef DEGTORAD` and a new body), which the 2026-11-24
ruling counts as a macro outside its home ([CONTRIBUTING.md](../../CONTRIBUTING.md): "a variant or unbracketed copy of
an inline or macro"). With the home macro in its place the float code changes: one multiply by a folded constant where
the copy kept the original's separate multiplies. In `BoneNode_c::EulerToQuat` (6171f0), Maths.h's
`#define DEGTORAD(x) ((x) * PI / 180.0f)` (Maths.h:14) is 218 bytes off.

**Try:** compare the two bodies' brackets before anything else. cl 13 reassociates a chain of float multiplies and
divides by constants ([decompiling.md#floats](../decompiling.md#floats-floats)), and here it carries
`DEGTORAD(euler->x)` into the next line's `tx = rx * 0.5f` (BoneNode.cpp:322-328) and folds the 1/180 into the 0.5f.
A bracket stops it. BoneNode's copy `#define DEGTORAD(x) (((x) * PI) / 180.0f)` (BoneNode.cpp:13) and the call sites'
own brackets, `rx = (DEGTORAD(euler->x));` (BoneNode.cpp:322-324), give four levels in all and match. Written out with
fewer brackets it's 8 to 14 bytes off (mac, #4071). The brackets are there only to steer cl, so the copy stays tagged
`FAKEMATCH (#4061)` (BoneNode.cpp:8-13). aud45 (#4074) re-ran the 218 bytes and kept the tag.

Where the variant differs from its home only in brackets that don't split a float chain, the home gives the same
bytes, and the copy goes:

- weather.cpp's `WEATHER_MAX`/`WEATHER_MIN` were Maths.h's `MAX`/`MIN` with other brackets. All 16 uses are now `MAX`
  and `MIN` (weather.cpp:188, 328-329), and whole-file try-func has 0 failed.
- A variant that is two home macros put together can be written as them. Transmission.cpp's
  `CLAMP` of the form `lo > MIN ? lo : MIN` is exactly `MAX(0.1f, MIN(1.0f, x))` (Transmission.cpp:212), with the
  same bytes. `CMaths::Clamp` there is 681 bytes off.
- Camera.cpp uses Maths.h's `DEGTORAD` as it is (Camera.cpp:114-115). Its own brackets are enough there to keep
  `FOV * 0.5f` apart from PI / 180, so the original's two multiplies stay.

A macro with the file's own name, not the home's, may not be a copy at all; see
[11-24-1405 (a file's own macro)](2026-11-24-1405-a-files-own-macro-isnt-a-copy-of-a-header-inline-that-libgtasa-inlines-nowhere-in-the-file-so-count-the-inlines-users-before-tagging-it.md).
