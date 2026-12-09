# 2026-12-03: the last copy out of order, CBoundingBox::GetBoundRadius, by its body after CColModel: `link7.py --matching` matches (#4475, #4863)

**Census before** (main 88be10309, posted on #4475/#4476): own 0 of 473 objects, 1 copy out of order
(streaming.obj's CBoundingBox::GetBoundRadius at 406ce0, the original's 406d40), LINK 7's image 90 bytes off, all of
them that copy, the neighbours it shifts and 12 bytes of calls to them (residue 0).

**Done:** ColModel.h declares GetBoundRadius in CBoundingBox and defines it `inline` at the end of the header, after
CColModel, tagged FAKEMATCH #4863 (cleanup + ai, sub-issue of #4475) under the standing approval of 2026-11-29.
- streaming's IL: the stub (EmptyStreamingFunction0) at 7,098, GetBoundRadius in the class at 7,924. Its copy has
  to come after CVector(float, float, float)'s precompiled record (0x25eb = 9,707 in precompiled_streaming.h's
  `.pch`) and ahead of Magnitude2D's. After CColModel the body is parsed after CCollisionData's and CColModel's
  inlines (~10,100). Nothing else in streaming's run moves (lk1's objord.py: moved copies 15 -> 14, the 14 all other
  objects' copies).
- The out-of-class definition costs every unit that reads ColModel.h one symbol (count windows: Stats 55a780 -1..+1 ->
  -2..+0, PedGroup 5f8180 -2..+1 -> -2..+0). The const `GetCollisionData() const` declaration paid it back: libGTASA's
  DWARF declares it, but no unit defines it and PC has no code for it, so under the maintainer's 2026-11-23 rule it
  doesn't count as a backed declaration. Windows are back to the csv's.

**Learned:** sh2's and lk1's IL-only search looked for more IL ahead of ColModel.h; moving the one body later inside its
own header needs ~2 KB less search: the header's own later inlines are the IL. A one-unit sweep of 403 single include
lines after the stub found only overshoots (+CVector(float,float,float) moved) in the 38 it ran before I stopped it.

**Census after:** `link7.py --compare`: own 0, COMDATs 0 of 16,173, `.rdata`/`.data`/`.bss` groups in place, copy_order
0 in 0 objects, residue 0 bytes. `link7.py --matching`: **matches**, both exes (compact 23343eaa…, normal
config/gta_sa_normal.sha256).

**Next:** #4477, the flip (LINK7_BY_DEFAULT) with the Normal ruling (LINK's own output, no passes, no sha256).
