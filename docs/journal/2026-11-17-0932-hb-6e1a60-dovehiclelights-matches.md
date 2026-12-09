# 2026-11-17: hb, DoVehicleLights (6e1a60) matches (FAKEMATCH #3027)

**Done:** `CVehicle::DoVehicleLights` is accepted, 74 instructions (27 masked) to 0. The change is in DoHeadLightEffect,
which it inlines twice: the second corona's colours are chained (`colR = colG = lightIntensity * 190.0f;`, and 210.0f),
where Android has two statements. DoHeadLightEffect (6e0a50) still matches. Tagged FAKEMATCH #3027 (cleanup).

**Learned:**
- No change from (each kept 6e0a50 matching unless noted): unused int locals (1 to 20) or CVectors (#3019's numbering
  lever), `m_vehicleType` for `GetVehicleType()` in any of the three train tests, dead `if (0)` escapes of dotProd,
  lightToCamDist or lightPos (#3022's lever; lightToCamDist's gives 157), a copy of dotProd for the pushes, a raw
  integer copy of it, `(bool8)`, De Morgan or `?:` forms of the forcedOff argument, `bOffFR`/`bOffFL` locals (391),
  volatile bForcedOff/bForcedOn/nLightFlags as probes (118-191, dotProd still dropped), ternary or if/else
  dotProdTest and lightSize (77-81, 6e0a50 2-4 off), lightFxId1/2 moved (6e0a50 16-110 off). c8e's 70/23 form
  reproduced and read: 449 in a register, the hoisted 0.075f store and dotProd still reloaded. The same with `0.3f *
  0.25f` or a named constant for the store.
- A scratch copy of `tools/patch-c2.py` that prints each dropped range's free set (and logs C2's "neighbour emptied"
  and call-crossing intersection paths) showed dotProd still had ebx when dropped. The earlier notes' "ebx had already
  left its free set" was wrong. It was handed back as a group when colG's short piece (a copy of colR, prio 34) took
  ebp. That pointed at colR/colG, and chaining them made one range of prio 48. Symptom:
  2026-11-17-0932-a-cse-copy-*.
- The repo's logging-cl.py fails on Windows when `build/logging-cl/BIN.partial` is left over (C2.DLL copied read-only).
  Making the copy by hand with `os.chmod(..., S_IWRITE)` worked. Not fixed here (tools are outside the task).

**Next:** #3027: check libGTASA's rows and columns for the two colour lines (deps/compact and libGTASA.so weren't on this
machine). One row for both stores would back the chained form. The scratch C2 hooks (free set on `dropped`, the
107289af/10728baa and 10727194 paths) could go into patch-c2.py if they prove useful again.
