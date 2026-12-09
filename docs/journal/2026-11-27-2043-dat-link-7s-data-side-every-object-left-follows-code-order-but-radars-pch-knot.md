# 2026-11-27: dat, LINK 7's data side: every object left follows code order, but Radar's .pch knot

**Asked (maintainer, 2026-11-27):** the final build comes from the sources and the original tools only. On main,
`link7.py --compare` had `.rdata` 319 of 332 objects laid out as the original's (3 with symbols displaced) and `.data`
216 of 217 (1 displaced). For each object, find what differs and whether it's independent of the code-order work
(#3750), fix the independent ones with backed source changes, and record what's left on #3736.

**Answer:** none of the game objects has a data cause of its own that a backed source change can reach. Seven follow
`.text` emission order (copies or the original's own holds), one only carries their shift, and Radar's is the
precompiled header's (#4010). The 4 library objects and `.data`'s one were the measure's: the reference link names
them as another object's symbol. That's fixed in `link7.py --compare`, and `.rdata` is now **323 of 332, 0 displaced**,
and `.data` **217 of 217**.

## Done

- **The measure** (tools/link7.py `compare`). A symbol is now left out of the per-object layout counts when the
  reference link only has its name as another's:
  - an absolute symbol (LIBCMT fpinit.obj's `__fltused`, at 0 in the reference);
  - a name whose reference address is in another output section (RenderWare's VC6 copies of `"(null)"`,
    `"GenuineIntel"` and `"AuthenticAMD"` in `.data`, 8e240c/8e27f0/8e273c, which config/aliases/ give the COMDAT
    names of LIBCMT output.obj's and D3DX9 cpudetect/d3dxmathx3d's copies in `.rdata`, 8883f4/87ae44/881d40);
  - a name whose reference address is where LINK lays out that name, or another the reference has there, from another
    object or symbol: IDA's `__wctype` label on LIBCMT's `__ctype` (88c3f8; ctype.obj's own `__wctype` is 88c600), and
    names LINK's map has twice, of which the reference knows one (the statics `SetCompAlphaCB` of Entity.obj, and
    LIBCMT's `_fix_grouping`, `_strncnt` and `__tzset`).
  The bytes at all of those addresses are the original's in LINK's image (checked byte for byte). Section 0000
  (absolute and linker-defined) is left as it was.
- Measured on main b24e271ba, before and after:

  | `link7.py --compare` | before | after |
  |-|-|-|
  | `.rdata` input group laid out | 319 of 332 (3 displaced) | **323 of 332 (0 displaced)** |
  | `.data` input group laid out | 216 of 217 (1 displaced) | **217 of 217** |
  | `.bss` | 240 of 240 | 240 of 240 |
  | LINK section 0003 | 328 of 342 (286 at the address) | 332 of 342 (290) |
  | LINK section 0004 | 348 of 349 | **349 of 349** |
  | LINK section 0001 (`.text`) | 759 of 883 | 762 of 883 (the three statics' objects; no code moved) |
  | own functions out of place | 18 | 18 |
  | `.rdata` / `.data` bytes in place | 0x40ee4 of 0x47f22 (90.25%) / 100% | the same |

  `build.py --link-only --link7` on b24e271ba: 281,117 bytes differ in the compact exe, 277,426 in the patched one
  (279,842 patched on c72915f1a); the measure changes no bytes. Note for #3750's tracking: the `.text` objects line is +3 from this alone.

- **Radar.cpp without the precompiled header** (trial, not landed): its `.bss` breaks
  (`?airstrip_location@CRadar@@0EA`'s section 8276 bytes, config/data/ has 8272), so Radar.cpp was built with `/Yu`, and
  NO_PCH_UNITS isn't a way out for it.

## Learned

Per object, on b24e271ba (an input-section census of LINK's image against the reference's, a shift per input section,
plus each `.rdata` COMDAT's first referencing function in the object):

| object | what differs | cause | independent? |
|-|-|-|-|
| EventHandler.obj | `??_7CEventLeaderExitedCarAsDriver` (0x44, 8-aligned) after the five task constructors' vtables; its +8 band runs to 862e2c | its constructor's copy (original 4b8300) comes after OnEscalator..KillPed's (4b8670-4b8a00) | no: copy order. Must land with AEWeather's (rdl's warning, 24% otherwise) |
| AEWeatherAudioEntity.obj | 0.35636, 0.25, 0.0375 ahead of 1.75, 1/0.95 | AddAudioEvent (506800) emitted ahead of UpdateParameters, the original's own hold (aew) | no: own-function order |
| AECollisionAudioEntity.obj | ReportWaterSplash's `c1900000`/`3fd55555` after PlayBulletHit's `3bb60b61` | ReportWaterSplash(CPhysical *) (4dae40) held (uk3) | no: own-function order |
| streaming.obj | `__real@38000000` and `3cf5c28f` swapped (858b10) | CGeneral::GetRandomNumberInRange(int, int)'s copy (407180) ahead of CPopCycle::ShouldDealerBeStreamedIn's (406e60) | no: copy order |
| carctrl.obj | `??_7CEventAcquaintancePedHate` after `__real@38800100` | CVehicleStateEachFrame::GetSpeedX's copy (4210d0) ahead of the event's constructor copy (420e70) | no: copy order |
| PedGroup.obj | CTaskSimpleChat's vtable and string after BeStill's and three more | the task constructors' copies (5f65a0 against 5f6660-5f68c0) | no: copy order |
| AudioEngine.obj | six AE entities' vtables, and its EH tables (893ac8) | the AE constructors' copies; the AE headers (aeh's) | no: copy order |
| Camera.obj | a +4 band from 862e70 to its double at 8631f8 | EventHandler's +8 less AEWeather's -4 | no: nothing of its own |
| Radar.obj | the 16-byte header-constant block (MAX_HORIZ_MOUSE_ACCEL, HEADER_CONST_3_6, HEADER_CONST_50, COLMISSIONMARKER) ahead of RadarBlipSpriteFilenames' strings; the original has it at 86695c, after them | COLMISSIONMARKER is precompiled (specialfx.h), and a precompiled constant pulls the unit's plain `.rdata` ahead of its own data (rdl) | yes, but no backed lever: #4010's knot (s9p, 7194916483): specialfx.h out of the `.pch` breaks specialfx.cpp's `.bss` and puts Radar's and Shadows' COLMISSIONMARKER too early; a header of their own is a declaration outside its home; no-PCH breaks Radar's `.bss` (above). The maintainer's (tools/PCH) |
| LIBCMT ctype/output, D3DX9 cpudetect/d3dxmathx3d, fpinit (`.data`) | names only | the reference's naming (above) | fixed in the measure |

`.data` and `.bss` are all in place, and every `.rdata` COMDAT comes from the original's object. So once #3750's copy
order is right (and AddAudioEvent's and ReportWaterSplash's holds with it), the only data left is Radar's 16 bytes.

## Next

- #3750: EventHandler's LeaderExitedCarAsDriver copy together with AEWeather's AddAudioEvent hold; the copies above.
- Radar's `.rdata` (and script9's FAKEMATCH under #4010) wait on the maintainer's call on how the original's
  precompiled header held specialfx.h's COLMISSION constants.
