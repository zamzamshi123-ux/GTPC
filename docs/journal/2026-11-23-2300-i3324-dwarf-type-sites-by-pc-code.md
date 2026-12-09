# 2026-11-23: i3324, FAKEMATCH #3324's DWARF-type sites read against PC's own code

**Job:** every `FAKEMATCH (#3324)` tag outside Camera.cpp (Camera.cpp is held by i3473), grouped, with a rule per
group; land what drops a tag without an invented form, record the rest on #3324.

On main 7bf05255e there were seven tags: Lines.cpp's colours, weather.cpp's VarIndex, Init_overlay.cpp's TimeCycle
`i`, VisibilityPlugins.cpp's GetModelInfo `index`, handy.cpp's `retval`, and Camera.cpp's ModelIndex and TargetCoors.
fmv's conversion-column rule (the operand order of a mixed compare) doesn't apply to any of these: none of them is a
compare of two types. The DWARF types were measured before (th, renum, typ), so I measured only new forms, and read
the original's code at each use of the local to see what width and sense it keeps.

## Notes as I go

- **RpGeometryReplaceOldMaterialWithNewMaterial (734de0), retval: LANDED.** The DWARF types the *function* bool8 too
  (`DW_AT_type "bool8"` on the subprogram, decl 999), and Android's text has `bool8` for both. typ measured retval
  alone under our `bool` return (19 bytes off). With both bool8 (handy.cpp, handy.h and CustomCarPlateMgr.cpp's own
  declaration), handy.cpp and CustomCarPlateMgr.cpp are 0 failed. The decorated name changes (`YA_N` to `YAE`), so the
  rows in config/matched/Game/RwStuff/handy.csv and config/aliases/Game/Renderer/CustomCarPlateMgr.csv change with it.
  Rule: when a local is returned, check the function's own DW_AT_type before measuring the local alone.
- **CVisibilityPlugins::GetModelInfo (732260), index: RV.** The original reads the word and compares 16 bits (`mov ax,
  word ptr [ecx+eax]; cmp ax, 0xffff`), and sign-extends only for the array index. An int32 local makes cl extend at
  the load (13 bytes off). That's a 16-bit value, the same reading as nFoundBoats' 8-bit count in bl. typ had pointed
  at RV when adding the site; it was never graded.
- **CWeather::Update (72b850), VarIndex: RV.** `WindVariation[(VarIndex + 1) % 16]` is `lea ecx, [eax+1]; and ecx,
  0xf` in the original. With Int32, cl gives its signed remainder (`and 0x8000000f; jns; dec; or 0xfffffff0; inc`),
  which is what the original itself has for the signed `% 64` earlier in the function (72b903), so the original's
  VarIndex is unsigned. libGTASA can't say: clang folds `((t >> 10) % 16 + 6) % 16` to `(t >> 10) + 6 & 15` either way.
- **CLines::RenderLineWithClipping (6ff4f0), the eight colours: RV.** Mobile's RwIm3DVertexSetRGBA writes an RwRGBA
  temporary (the tempRGBA blocks at 110/113, with `uxtb`s), so mobile truncates in the macro. PC's SDK macro (d3d9
  rwcore.h) shifts its arguments unmasked, and the original keeps only the low byte of each ftol (`mov bh, al`, `mov bl,
  al`, `movzx edx, al`). With Int32 locals cl packs the 32-bit values (253 bytes off).
- **CTimeCycle::Initialise (5bbac0), i: tag stays.** With `int i` cl indexes with i itself (`xor esi, esi`, `lea edi,
  [esi+esi]`); the original keeps two strength-reduced offsets and a down-counter from 23 (`mov [esp+0x18], 0x17`), as
  cl does for our Int16. PC never holds i's value, so its code shows no width: a codegen difference, not RV.
- **Camera.cpp's ModelIndex and TargetCoors:** not touched (i3473 holds Camera.cpp).

## What I learned

- A returned local's type has a partner: the function's DW_AT_type. Measuring a DWARF local type under our return type
  can fail only because of the conversion at the return.
- For a DWARF integer type that doesn't match, read the original's code at each *use*: a 16-bit compare, an 8-bit
  register, an unsigned remainder (`and` without cl's `jns` fix-up) is PC keeping a value of another width or sense,
  which is the maintainer's RV class (#3296). When PC only strength-reduces the variable away, its code says nothing.
- A signed `%` by a power of two in the same function is a useful control: it shows what cl emits for the signed case.

Gates: see the pull request.
