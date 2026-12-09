# The Steam re-release

What [dual matches](decompiling.md#dual-matches) compare against, and how `tools/securom/steam.csv` and `deps/vc10` were made.

The Steam exe (`gta-sa.exe`, 5,971,456 bytes, sha256 `15e3cfedba9a841df67d8194e7249afb493b0e10d6138fb8ebab2c136e543efb`)
is a 2014 rebuild of the game with Visual Studio 2010 SP1. It's a game file, so it goes in `deps/steam/gta-sa.exe` by
hand, from `steamapps/common/Grand Theft Auto San Andreas/` of a Steam install, and never in the deps zip.

## tools/securom/steam.csv

`address,steam_address,steam_size,confidence`: a 1.0 (compact) function and where it is in the Steam exe.

- **242 function rows**, `certain`, `likely` or `uncertain`: every function `tools/securom/rewritten.csv` has as moved that
  wasn't matching on 2026-11-10, but for `470070`, a flag setter VC10 inlined everywhere. `steam_size` is the bytes of
  the instructions reachable from Steam's entry point. 147 are `certain`, 94 `likely` and 1 `uncertain`
  (`40bda0 CStreaming::StreamPedsIntoRandomSlots`, which VC10 inlined so much it's 187 bytes against 413).
- **90 more function rows** for the patched kind, every function `tools/securom/rewritten.csv` has as patched that was a draft
  or still asm on 2026-11-12: 63 `certain`, 27 `likely`. Two of them (`42f5a0`, `6af420`) were `light` rows before, at
  the same Steam address. [The patched rows](#the-patched-rows) has how they were made.
- **263 `light` rows**, without a size: pairs only for checking references by, functions and globals that dual
  functions refer to. The whole-exe matcher below paired them, which is only a light check on its own, so each was kept
  only where a dual function's VC10 reference went to the same Steam address. `dual.py` never compares a `light` row's
  function. Where the two disagreed (11, mostly globals the data map crossed over, and `5072b0`, which it put one
  function early) or the matcher had no pair (16), there's no row and the reference stays unchecked.

### How the function rows were made

1. **Steam's functions**: recursive descent from the entry point and from every `.reloc` field outside `.text` that
   points into it (vtables, function pointer tables), adding call targets, code pointers, jump tables and 16-byte aligned
   code after `CC` padding. That found 27,324 starts and decoded 94% of `.text`.
2. **Features**: for every function of both exes, its references in order (calls, absolute data references, immediates of
   0x100 or more), each turned into something that's the same across compilers where possible: an import's name, a
   string's text, a float's value, or the constant.
3. **Matching**: seeded with 2,538 functions whose masked bytes are unique in Steam, and imports paired by name. Each
   matched pair's references were aligned, and unknown ones at the same place voted for new pairs, accepted with a size
   ratio of 0.4 to 2.5, a mnemonic similarity of 0.3 or more and 2 or more votes, or Steam keeping 1.0's order there.
   Vtable slots, rare tokens and gaps between two matched neighbours did the rest. It came to 14.6k functions and 8.8k
   data addresses.
4. **Link order**: VC10 kept 1.0's order of objects and functions, as 97% of consecutive matched pairs go up in both. A
   pick that isn't between the Steam images of its 1.0 neighbours is suspect, and an audit of every row by that fixed
   three wrong picks (4072a0, 40faf0, 424160). 32 rows were decided by hand.
5. **Confidence**: `certain` is a unique byte match, or between the right neighbours with 2 or more known references,
   75% of them shared and a size ratio of 0.55 to 1.8, or checked by hand. `likely` is between the right neighbours with
   half the known references shared, or the same shape for tiny functions with no references, or 3 or more references
   agreeing. Tiny accessors (pool `atIndex` and `handleOf`, flag getters) are told apart only by position and shape, so
   identical twins could be swapped. `uncertain` is the rest.

The MD5 functions at 401fbb, 40374c, 403902, 403c14 and 403c88 are never referred to in Steam, so they were taken at the
same address, where the MD5 object lines up byte for byte but for SecuROM's swaps. 14 rows were flagged for a look,
their references differing beyond what the compiler change explains: 406460, 407dd0, 409a90, 40a150, 40a400, 40b080,
40bda0, 4104e0, 43c190, 444530, 44de00, 45a980, 460df0 and 49ca50.

### The patched rows

`tools/securom/rewritten.csv` has 707 `patched` functions, where SecuROM replaced single instructions by a `jmp` to a stub. On
2026-11-12, 78 were drafts and 12 still asm (the rest were 10 `equivalent` and 607 `matching`); those 90 have rows, made
with the same recursive descent, features, whole-exe matcher and confidence rules as the moved ones above. The matcher
was run again over the `config/functions.csv` of that day (14,579 functions paired, 8,780 data addresses; every one of
the 90 got the same pick as from the first run's state). In the compact exe, the `jmp` to a stub costs a function the
reference the replaced instruction had, and nothing else.

Three things were added, all to the Steam side and the comparison, not to the rules' thresholds:

- **Jump tables.** Step 1's gap pass decodes a jump table that follows a `ret` on a 16-byte boundary as code, and then
  doesn't know it as a table, so a switch function's body stopped at its `jmp [reg*4 + table]`
  (`ProcessCommands1200To1299` came to 103 bytes of 6,200). The patched rows' bodies follow each such table entry by
  entry while `.reloc` covers the entry and it points back near the function, and only stop at a decoded start that
  something calls or a data field points to (a false start in the middle of a function, as `5d0950` and `5d0b40` in
  `LoadCdDirectory`, isn't one). `steam_size` is the bytes reachable that way. For the 242 moved rows it gives the same
  size for 237; the other five are four switch functions whose rows count less than this (`44a210` 64 against 200,
  `45d4b0` 170/247, `45d6c0` 150/227, `45dde0` 113/190), and `40374c`, a linear row a byte short. Those rows weren't
  changed: a smaller size only checks less.
- **Floats by value.** VC10 keeps many float constants as doubles in `.rdata`, so a `d:` feature is compared as the
  float it rounds to, where it's exactly one.
- **Distinct references.** VC10 loads a constant once where cl 13 loads it at every use, which the shared-references
  count reads as disagreement. A pair the rules leave `uncertain` was taken as `likely` where at least 75% of its
  distinct known references are shared, at a size ratio of 0.55 to 1.8, between the right neighbours or with 3 or more
  of them: `415cf0` (all four calls and both constants shared) and `73af00 FireOneInstantHitRound` (every call in the
  same order, but placed elsewhere in Steam).

14 were decided by hand: the matcher had no pair for 12, a wrong one for `403d60` (`60f550`, outside the window), and
the rules left `4165b0` `uncertain`:

- Switch functions whose Steam body had been cut short, each the only start spanning the window between its matched
  neighbours: `41da30 CCarAI::UpdateCarAI`, `45f380 CReplay::PlayBackThisFrameInterpolation`, `48b590
  ProcessCommands1200To1299`, `4cad90 rwD3D9RasterRenderGeneric`, `4eccf0 ProcessMissionAudioEvent`, `52fe10
  GetControllerSettingTextKeyBoard`, `583b40 CRadar::DisplayThisBlip` and `5b6170 CStreaming::LoadCdDirectory`.
- `496270`, `5f1fa0`, `6d85f0 CVehicle::FlyingControl`: the only start of their size between the neighbours.
- `4cc970`: the fourth of four Steam functions between the neighbours, as 1.0 has four of the same sizes there.
- `403d60`, the `vector constructor iterator`: at the same address in Steam, where the MD5 object lines up, the same
  loop in VC10's frame form (`certain`).
- `4165b0 CCollision::TestSphereTriangle`: the only start between its two matched 1.0 neighbours, every distinct call
  shared, and the only floats it lacks are 0 and 1, which VC10 loads with `fldz` and `fld1` (`likely`).

The other picks, and the hand ones above without a stated confidence, went through the same rules on the rebuilt
features. Of the 90, `dual.py --mapped` on 2026-11-12 found VC10 gives Steam's bytes for 7 of the drafts (`415cf0`,
`47a760`, `496270`, `4cad90`, `4e13a0`, `51cc30`, `587000`), which settles those pairs, though none is dual yet as cl 13
differs; 70 differ on both sides, 12 are asm only and 1 matches already. No other function row or `light` row had any of
the 90 Steam addresses, and the window audit (the best other candidate between the neighbours, scored on the full
bodies) found no closer rival for any.

### Rows raised on 2026-11-14

Thirteen function rows were made `certain` by hand (solo35), eight of them new rows for `patched` functions that were
already `equivalent` on 2026-11-12, so st1 never made them. Each is between the Steam images of its `certain` (or
unique-byte) neighbours, with the matcher's pick as the only candidate, and its callers agree: every 1.0 caller the
matcher pairs goes to a Steam function that calls the pick, and back. `steam_size` is the bytes reachable from the
entry, as for the others.

| 1.0 | Steam | was | evidence |
|---|---|---|---|
| 44de00 | 451780 | likely | 15th of 18 functions between `certain` 44d520 and 44df60 on both sides, neighbours' sizes alike; its one caller `CStreaming::LoadScene` pairs; VC10 inlined `MarkRegionsForCoors` into it (350, -3000, 750) |
| 45def0 | 462910 | likely | 2nd of 6 between `certain` 45dde0 and 45ebb0; all 4 callers pair (`StorePlayerInfoVariables` by unique bytes); VC10 gives Steam's bytes but for a byte member at 0x146 that Steam copies and 1.0 hasn't |
| 451b70 | 4557c0 | none | 3rd of 5 between `certain` 451350 and 452160, sizes alike; its one caller `CTaskComplexWander::UpdatePathNodes` pairs; `FindNodeClosestToCoors` call shared |
| 4efb10 | 4fba20 | none | between `certain` 4eccf0 and unique-byte 4f2040; 118 of 141 callers pair, all to callers of 4fba20, none against |
| 5674e0 | 5807f0 | none | between `certain` 566140 and 587000; 58 callers pair to callers of it, 1 doesn't (`CExplosion::Update`, a 1,294 against 567 byte pick) |
| 5918e0 | 5a6d90 | none | 6 of 7 callers pair (the one that doesn't is `AddGotoPt`, whose pick is 374 bytes against 275, so probably inlined there) |
| 5922c0 | 5a7870 | none | recursive, its 3 self-calls and its caller `GetBoundingBox` pair |
| 595250 | 5aae20 | none | the only start between its neighbours; Steam's 5aaf50 is 1.0's 595320 (its 6 and 1 calls, the 2 and 0 ones inlined, then a tail jump) |
| 6f52d0 | 6f88f0 | none | all 4 callers pair (the CAutomobile, CBike and CBoat constructors and `CPlane::ProcessFlyingCarStuff`) |
| 6c2230 | 6f5530 | none | 20 of 22 callers pair; the two that don't are `CShopping::StoreVehicleMods`, whose pick is 127 bytes against 312 |
| 45c4b0 | 460b10 | likely | its one caller is 45def0 above, whose Steam function calls 460b10; VC10 gives the draft's 661 bytes exactly |
| 436540 | 438c50 | likely | 19th of 111 between `certain` 430050 and 43a7b0, the three before it alike in size; all 3 callers pair |
| 6513a0 | 677940 | likely | 3rd of 509 between `certain` 650bb0 and 665760, neighbours' sizes alike; 13 callers pair, none against |

Left as they were: `52f590 SetMouseButtonAssociatedWithAction`, whose only Steam candidate (53d870, the only start between
its neighbours) has no callers left and `CControllerConfigManager`'s members 8 bytes further on, so it can't be dual
whatever the pair; `531f20 ReinitControls`, which Steam's callers of it don't call (inlined or changed); the other
`likely` drafts and asm rows, whose callers pair only through the matcher's own picks.

Raised later the same day (asmonly, #2498), by the same checks:

| 1.0 | Steam | was | evidence |
|---|---|---|---|
| 492cb0 | 498640 | likely | between `certain` 48e610/493f00 and 492d10/4986a0; the run ahead of the anchor pairs one for one, 492c80/498610 (`[ecx+18h]` bit 8), 492c90/498620 (byte through `[ecx+480h]` to +84h), 492cb0/498640, 492cf0/498680 (+0cch), 492d00/498690 (+30h); its body is unique in Steam and 1.0's but for the frame and the alignment filler; its one caller each way pairs: 1.0's 495419 in `ProcessCommands1600To1699` (493fe0) and Steam's 49ae74 in 499ad0, the same slot of the command handler table (8a61a8 / 914bf0, next to `certain` 496e00/49ccb0), both `lea eax, [reg - 642h]; cmp eax, 61h`, the call after `CollectParameters(2)` and `GetActualScriptThingIndex(ScriptParams[0], 6)` with a 36-byte stride into `ms_userLists` |

## deps/vc10

`bin/`, `include/` and `lib/` of the `VC` folder of Visual C++ 2010 Express RTM
(<https://archive.org/details/vs-2010-express-1>, `VS2010Express1.iso`, sha256
`a9d5dcdf55e539a06547a8ebbc63d55dc167113e09ee9e42096ab9098313039b`), with these files of the SP1 DVD
(<https://archive.org/details/mu_visual_studio_2010_sp1_x86_dvd_651704>, sha256
`fce24f0e3f95fdeb54b806be3266f3b61a1e6b5b78c7e6c13c36fc1a6f5ba0ad`) over them, from its `msp` and `VS10sp1-KB983509`
patches. `bin/cl.exe` is 16.00.40219.01, sha256 `e4208d3e6a09087ad673cb061559f6f16259218fe9d88f6617fdf33f28c594fb`.
There's no Windows SDK in it: `tools/vc10.py` uses `deps/vc7`'s platform SDK headers, as nothing is linked.

```
SP1 msp/FL_Headers_agents_h -> include/agents.h
SP1 msp/FL_Headers_concrtrm_h -> include/concrtrm.h
SP1 msp/FL_Headers_concurrent_queue_h -> include/concurrent_queue.h
SP1 msp/FL_Headers_concurrent_vector_h -> include/concurrent_vector.h
SP1 msp/FL_Headers_ppl_h -> include/ppl.h
SP1 msp/FL_c1_dll_3958_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> bin/c1.dll
SP1 msp/FL_c1xx_dll_67102_67102_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> bin/c1xx.dll
SP1 msp/FL_cl_exe_7279_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> bin/cl.exe
SP1 msp/FL_clui_dll_95594_95594_x86_enu.3643236F_FC70_11D3_A536_0090278A1BB8 -> bin/1033/clui.dll
SP1 msp/FL_eh_h_3960_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> include/eh.h
SP1 msp/FL_intrin_h_106236_106236_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> include/intrin.h
SP1 msp/FL_libcmt_lib_7051_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/libcmt.lib
SP1 msp/FL_libcmt_pdb_11022_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/libcmt.pdb
SP1 msp/FL_libcmtd_lib_4724_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/libcmtd.lib
SP1 msp/FL_libcmtd_pdb_4737_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/libcmtd.pdb
SP1 msp/FL_libcpmt1_lib -> lib/libcpmt1.lib
SP1 msp/FL_libcpmt1_pdb -> lib/libcpmt1.pdb
SP1 msp/FL_libcpmt_lib -> lib/libcpmt.lib
SP1 msp/FL_libcpmt_pdb -> lib/libcpmt.pdb
SP1 msp/FL_libcpmtd0_lib -> lib/libcpmtd0.lib
SP1 msp/FL_libcpmtd0_pdb -> lib/libcpmtd0.pdb
SP1 msp/FL_libcpmtd1_lib -> lib/libcpmtd1.lib
SP1 msp/FL_libcpmtd1_pdb -> lib/libcpmtd1.pdb
SP1 msp/FL_libcpmtd_lib -> lib/libcpmtd.lib
SP1 msp/FL_libcpmtd_pdb -> lib/libcpmtd.pdb
SP1 msp/FL_link_exe_10395_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> bin/link.exe
SP1 msp/FL_ml_exe_19621_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> bin/ml.exe
SP1 msp/FL_msvcmrt_lib_92271_92271_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/msvcmrt.lib
SP1 msp/FL_msvcmrtd_lib_92272_92272_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/msvcmrtd.lib
SP1 msp/FL_msvcprt_lib_13701_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/msvcprt.lib
SP1 msp/FL_msvcprtd_lib_3974_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/msvcprtd.lib
SP1 msp/FL_msvcurt_lib_102954_102954_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/msvcurt.lib
SP1 msp/FL_msvcurtd_lib_102955_102955_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/msvcurtd.lib
SP1 msp/FL_ptrustm_lib_136980_136980_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/ptrustm.lib
SP1 msp/FL_ptrustmd_lib_136981_136981_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/ptrustmd.lib
SP1 msp/FL_ptrustu_lib_136982_136982_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/ptrustu.lib
SP1 msp/FL_ptrustud_lib_136983_136983_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/ptrustud.lib
SP1 msp/F_algorithm_for_inc -> include/algorithm
SP1 msp/F_crtdbg.h_for_inc -> include/crtdbg.h
SP1 msp/F_dvec.h_for_inc -> include/dvec.h
SP1 msp/F_immintrin.h_for_inc -> include/immintrin.h
SP1 msp/F_vector_for_inc -> include/vector
SP1 msp/F_xstring_for_inc -> include/xstring
SP1 msp/cvtres_exe_4_37635_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> bin/cvtres.exe
SP1 VS10sp1-KB983509/FL_c2_dll_11003_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> bin/c2.dll
SP1 VS10sp1-KB983509/FL_msvcrt_lib_11021_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/msvcrt.lib
SP1 VS10sp1-KB983509/FL_msvcrtd_lib_3977_x86_ln.3643236F_FC70_11D3_A536_0090278A1BB8 -> lib/msvcrtd.lib
SP1 msp/F_ammintrin.h_for_inc -> include/ammintrin.h (new in SP1)
SP1 msp/F_REDIST_DLL_APPLOCAL_msvc{r,p}100_x86 -> bin/msvc{r,p}100.dll (app-local runtime for cl)
```

Under wine, cl 16 runs in the project's prefix with `WINEDLLOVERRIDES="mscoree,mshtml=;msvcr100,msvcp100=n,b"`, so that
it takes the `msvcr100.dll` next to it rather than wine's own.
