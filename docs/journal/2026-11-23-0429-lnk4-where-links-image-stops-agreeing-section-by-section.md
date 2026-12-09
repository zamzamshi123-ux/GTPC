# 2026-11-23: lnk4, where LINK's image stops agreeing with the original, section by section (#3736)

**Job:** with `--emulate-order` standing in for the function order (#3750), run the matching attempt and
postlink.py on it, find each section's first drift and its cause, fix what has evidence, and record the rest.

**Done:**
- `link7.py --compare` runs postlink.py's passes but the header on a copy of LINK's link
  (build/link7/gta_sa_passes.exe; `postlink.run(..., header=False)` leaves out the header and truncate passes) and
  prints, per section of the original, how many bytes of the reference link's input sections LINK's image has at the
  original's address, pointers aside, and the first input that isn't there (`section_drift`). A pointer is a byte
  the input's relocations cover, or 4 bytes that read as an address in the image (or a branch to one) in both images.
- `reference_map` leaves out ld's list of discarded input sections. They have no output section and address 0, and
  `object_order` ranked every data-only object of asm/ by them, so every one came right after HASP4, ahead of every
  game object's `.rdata` and `.data`.
- LINK isn't given asm/'s 00858378, 008a1fa4 and 008a5a4c, which it writes itself, and postlink.py's new delay names
  pass writes asm/'s pad bytes of the delay-load hint/name table over the link's
  ([symptom](../symptoms/2026-11-23-0429-three-runs-of-zeros-asm-keeps-and-the-delay-load-names-padding-are-the-linkers-own.md)).
  ld's link already has asm/'s table and is left as it is, so both builds are the same bytes.
- Each weak external goes in an object of its own right after the first object that asks for its name, and HASP4's
  names after its last object, sorted (`placed_aliases`). The IAT goes from 55 slots out of the dump's order to 7
  ([symptom](../symptoms/2026-11-23-0429-link-meets-an-objects-names-in-its-symbol-tables-order-and-a-dlls-iat-follows-where-each-was-first-met.md)).
- streaming.cpp no longer defines `CStreamingInfo::SetNext` and `SetPrev`. Nothing calls them, the original has
  neither, and Android has them for `SortRequests`, which PC hasn't. Under LINK they put ColBox.cpp and everything
  after it 0x70 late ([symptom](../symptoms/2026-11-23-0429-under-opt-noref-every-function-an-object-emits-stays-so-a-definition-the-original-lacks-moves-everything-after-it.md)).
  The build is the same bytes, as ld never placed them.

**Measured** (`link7.py --emulate-order --compare` on e98214455's objects; before / after):

| section | bytes in place, first that isn't |
|-|-|
| .text | 1.57% from 40ede0 / 5.32% from 4207a0 |
| .rdata (the IAT apart) | 11.52% from 8583c0 / 15.12% from 859c60 |
| .data | 3.88% from 8a5a80 / 73.04% from 8d21f8 |
| _rwcseg, _TEXT_HA, _rwdseg, .rsrc | 100% / 100% |
| IAT slots out of the dump's order | 55 / 7 |

Without `--emulate-order`: .text 1.38% (from Building.cpp's first function), .rdata 14.83%, .data 72.89%. The raw
byte counts (`--compare`'s first lines) went .rdata 22.41% to 26.89% and .data 96.23% to 98.75%.

**Left, by kind, with the first of each** (the list is in docs/decompiling.md#linking-with-link-70):
- .text: 15 functions cl writes out that the original hasn't (0x180 bytes; carctrl.cpp's `CMaths::Clamp` first);
  inline copies LINK keeps from another object than the original's, from 4207a0 (carctrl.cpp's `asinf`,
  `CMatrix::GetUp`, `CTimer::GetTimeStepInSeconds`); the import thunks, which follow the IAT.
- .rdata: 4 zero bytes at 859c5c that no input has (the reference link's fill between replay.cpp's `GtaSA29` and
  `replay.rep`), then alignment-phase shifts of 4 to 0x18; AEUserRadioTrackManager.cpp's wmsdkidl.h GUIDs in 10 runs
  out of order; asm/'s data inside other objects' runs (00862f98 in Camera.cpp's, 0086d9c0 in TaskAttack.cpp's,
  00884c39 among the libraries'); GUID_NULL twice (asm/'s and Uuid.lib's).
- .data: asm/'s 008d21f8 and 008d2218 inside PedFight.cpp's run.
- IAT: AEPCTrackLoader.cpp asks for `lstrcatA` before `lstrcpyA`, and osw.cpp for `GetWindowRect` later than the
  original's did.

**Learned:**
- ML 7 writes an object's undefined names in their declaration order. cl doesn't use first use: AEPCTrackLoader.cpp
  calls lstrcpyA first everywhere and its object lists lstrcatA first.
- LINK's delay-load pad byte changes between links (`R`, `*`), so it's buffer contents and no input decides it.

**Next:** the 15 functions written out (each its file's order or a definition PC hasn't), replay.cpp's 4 bytes, and
the 7 IAT slots (the order AEPCTrackLoader.cpp and osw.cpp ask for their imports in). The function order is #3750's.

**Gates:** see the pull request.
