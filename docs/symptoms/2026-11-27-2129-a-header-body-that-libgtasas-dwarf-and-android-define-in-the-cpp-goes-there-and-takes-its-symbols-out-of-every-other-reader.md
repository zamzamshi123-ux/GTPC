# A header body that libGTASA's DWARF and Android define in the .cpp goes there, and takes its symbols out of every other reader

Family: calls

**Symptom:** a unit's copies are held or out of the original's order, its `.cpp` is already in libGTASA's DWARF
definition order ([11-27-1648](2026-11-27-1648-a-cpp-written-in-the-exes-emitted-order-makes-cl-13-hold-other-functions-than-the-original-so-put-its-definitions-in-libgtasas-dwarf-order.md)),
and moving its definitions changes nothing. hld2 (#3750 7226840125) found that's so for every hold unit left in cen6's
census: 47 of them were exactly in DWARF order already (IplStore, fxSystem, AnimBlendNode, AudioEngine, watercannon,
WeaponInfo and others), and the 29 with DWARF breaks, each moved in full and try-func'd, gained nothing. Six got
worse instead (hud +1, Game +2, PedAttractor +1, specialfx +1, AEGlobalWeaponAudioEntity +2, AEPedSpeechAudioEntity +3
own functions). Some of what's left is a body our header has in its class where the original's was in the `.cpp`.

**Try:** read libGTASA's DWARF with its inline instances (hld2's `fm/hld2/dw7all.json`, aud110's `dwx.py` over every CU)
for members that our header defines in its class but libGTASA defines in the unit's `.cpp`: a subprogram with the
`.cpp` as its decl_file, an out-of-line copy (`low_pc`) and inlined instances. If Android's `.cpp` defines them too, and
the `.cpp` is their only user, move the bodies word for word to the DWARF's place in that `.cpp` and leave the
declaration in the class. hld2's list of such members is `fm/hld2/hdrdefs.txt`. #4282 moved four:

| member | ours on main | libGTASA's | Android's | copies |
|-|-|-|-|-|
| CPlayerPedDataSaveStructure::Construct, Extract | savegame_overlay.cpp:475, :483 | savegame_overlay.cpp:756, :765 | savegame_overlay.cpp:646, :655 | 5d2430, 5d2470, the original's |
| CPPTriPlantBuffer(), ~CPPTriPlantBuffer | PC_GrassRenderer.cpp:229, :237 | PC_GrassRenderer.cpp:414, :429 | PC_GrassRenderer.cpp:215, :224 | 5db090, 5dac70, the original's |

savegame_overlay.obj went from 2 copies out of order to 0, and PC_GrassRenderer.obj from 4 to 1 once its `.cpp` was in
DWARF order as well (the header move alone gave 3). That's also why #4266's definition order did nothing there: the
bodies were in the header. On the squash against its parent a3bb11958 (aud117): seq3 493 → 488, `.text` in place
0x3f17e2 → 0x3f2355 (94.61% → 94.68%), objects at the original's address 757 → 758, 3 pairs fixed and 0 reversed, 0
symbols new or lost, the same bytes (hld2 measured 500 → 495 on 9de6d4ce6).

- **It frees count room.** Every other reader of the header loses the body's symbols. Init_overlay includes
  PC_GrassRenderer.h, and its room went from -15..+32 to -4..+32: the 11 are the constructor's in-class body (aud117,
  #3750 7228300570, measured by cwprobe on both sides). So this lever can pay for a change in a fragile unit, where most
  copy-order moves cost symbols there.
- **Check every reader first.** aud117 found no other reader using these members: SaveStructures.h's only includer is
  savegame_overlay.cpp, and PC_GrassRenderer.h's other readers (Game, Init_overlay, PC_PlantsMgr,
  PC_PlantsMgr_overlay) never construct a CPPTriPlantBuffer. A body some other unit inlines or calls would leave that
  unit with a link error, or with a copy of its own.
- **Spell it as the binaries do.** #4282 wrote the four as `inline` out-of-class definitions. libGTASA exports all four
  as strong symbols (`T` in `.dynsym`, armv7 and arm64), where a header or `inline` body is weak (`W`, 2191 of them),
  and Android defines them plainly. cl 13 at `/O2` (which includes `/Ob2`) expands them either way, so PC can't tell
  the spellings apart: without `inline` the build matches and the LINK 7 map differs only in the four rows' `i` flag.
  aud117's #4285 (merged as f175f49ee) dropped the `inline`, like the maintainer's CGamma move in #4273, which has none, so
  main has them plain (savegame_overlay.cpp:475, :483; PC_GrassRenderer.cpp:229, :237). aud117's lead: other
  `inline` out-of-class definitions in `.cpp` files may have the same issue (PedAttractor.cpp's ComputeFreeSlot is `T`
  in libGTASA).
- **Where it doesn't land yet.** PedAttractor's `operator new`/`delete` (libGTASA's PedAttractor.cpp:523/:530, Android's
  :524/:530) take PedAttractor.obj from 7 to 4, but PedGroup.h includes PedAttractor.h and PedGroup's 5f8180 then differs
  by 9 bytes (room -4..+1): patch in `fm/hld2/pedattr/pedattr.patch`. TaskCar's StopBopping (libGTASA's TaskCar.cpp:6908)
  costs +2 in every TaskCar.h reader by its own header comment, and Camera has no upward room. CPedStuckChecker's
  constructor (libGTASA's PedIntelligence.cpp:71) has 93 readers. hdm (#3750 7227602272) has claimed these with
  CJoySticks::ClearJoyInfo, CFont::GetHeight and CVehicle::ReduceVehicleDamage, to price them; its table wasn't posted
  at 21:29Z.

The line kind was approved for these files by zsrv, citing the user-accepted osw CGamma move on #4273 (7224220970) as
the precedent, and posted on #3750 (7226865811).
