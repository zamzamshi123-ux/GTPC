# cl 13's holds: forward calls hold callers, an implicit member holds its first user once per constructor link, and pass-mates come out in definition order

Family: tools

**Symptom:** `link7.py --compare` lists a function out of the original's address order, and #3750's census
([journal 11-26-0810](../journal/2026-11-26-0810-cen-census-of-the-62.md)) says it comes out early (H), waits on its own
later or implicit member (O), or waits on a header inline (I). Round 5 took #3750 from 84 to 42 of 11735 this way
(#4171, #4174, #4175, #4179, #4181, #4184), with the same bytes each time.

**Try:** work from cl 13's emission order, which ol0 wrote down
([11-26-0320](2026-11-26-0320-a-call-to-a-later-defined-function-holds-its-caller-even-when-the-callee-compiles-to-nothing-and-libgtasas-definition-order-places-what-the-emission-model-cant.md),
from [11-25-1535](2026-11-25-1535-a-units-emission-order-is-its-il-records-in-order-held-on-a-late-pch-inline-a-later-or-held-own-record-or-an-implicit-member-first-used-there-except-in-a-call-cycle.md)).
First come the functions that need nothing, in definition order. Then comes the unit's late batch of header inlines.
Last come the waiting functions, pass by pass, in definition order. This round added these rules:

- **A forward call holds the caller** (fwd, #4171, 84 to 73). Look for a callee that libGTASA's DWARF defines below its
  caller where ours defines it above. Then move the whole block of first-pass functions from that callee down, keeping
  their relative order. `CFileLoader::LoadPedObject` (5b7420) calls `FindPedRaceFromName`: libGTASA has the callee at
  5681 and the caller at 1585. `CAEAudioHardware::Service` (709) calls RescaleChannelVolumes (1000) and
  UpdateReverbEnvironment (1189), all libGTASA's decl_lines. EventHandler, PlayerPed and TaskBasic needed libGTASA's
  whole order (aud72: 0 inversions after, 7, 5 and 3 before). A held callee holds its caller even when it is defined
  above it.
- **"Callee late, caller early" rules out inlining** (aud72). A function that inlines a callee from the same file comes
  out in the first pass only if that callee is defined above it and doesn't wait itself. The original has
  `CPed::Dress` (5e0130) in the first pass, right after Undress, and `CPed::SetPedState` (5e4500) late. So PC's Dress
  can't have called SetPedState, although libGTASA's DWARF inlines SetPedState into Dress (call_line 8976, pedState
  1). Ped.cpp:4659 writes `SetPedState(PED_IDLE)` out. Restoring the call gave 2 out of place in Ped.cpp. Moving
  SetPedState above Dress as well gave 3, because SetPedState waits on `CPools::GetPedPool().GetIndex(this)`.
- **Implicit and in-class members** (imp, #4174, scratch units t1 to t18 in `~/.cache/gtasa-pc/fm/imp/t`):
  - R1: in-class user-declared members are records at the class, in the class's order.
  - R2: an in-class body that calls a member defined further down the class waits, and so do its callers.
  - R3: a compiler-generated member (implicit `operator=`, constructor, destructor, `??_G`) is a record right after
    its *first* user, which always waits, even when the member needs nothing. Later users are in place. An implicit
    member first used by another implicit member comes right after that one.
  - R4: a user-declared in-class member that calls an implicit one waits like any first user.
  - R5: the first `delete` of a class puts its `??_G` right after that function, which waits
    ([11-23-0709](2026-11-23-0709-only-a-units-first-delete-of-a-class-waits-for-its-scalar-deleting-destructor.md)).
  - R6: an implicit constructor or destructor made because a member's is out of line behaves as R3.
  - R7: a class template's members are records at the unit's end.
  - R8: vtable stores hold nothing.
  - R9: a derived class's in-class destructor is the first user of the base's implicit destructor. So it waits,
    and so do its `??_G` and the first deleting caller.

  AudioEngine.cpp went from 1 to 0 with `~CAEWeaponAudioEntity() {}` (AEWeaponAudioEntity.h:46; libGTASA's
  AEWeaponAudioEntity.h:52 declares it, not artificial). That put `??_G` right after Restart, at 506dc0 as in the
  original.
- **R3's first user includes any earlier inline body** (ccs, #4179). Any inline body that constructs the class counts,
  even one nothing calls: a file-scope `inline` function, an in-class static or non-static member, or an out-of-class
  inline member. It generates the implicit constructor at its own place, and the unit's first out-of-line user is then
  in place. An inline member that *is* used is held itself, and its caller waits.
- **A constructor chain waits once per link** (cm2, #4181). At libGTASA's place (16444, Camera.cpp:6489),
  `CCamera::ConeCastCollisionResolve` is Camera.cpp's first CColSphere user. cl 13 makes `??0CColSphere` right after
  it, and `??0CSphere` (implicit and non-trivial, because of CVector's constructor) after that. So `??0CSphere` comes
  out in pass 1 and `??0CColSphere` in pass 2, between GetLookFromLampPostPos and AddShake. ConeCast comes out in
  pass 3, between RestoreCameraAfterMirror and ProcessShake(), which is the original's 51a5a0, 51a5d0 and 51a6f0.
  aud78 tried `CColSphere() {}` (trial only). ConeCast then came out in pass 2 and dragged Process_Fixed and
  CameraColDetAndReact with it: 8 of 221 out of place.
- **Functions held to the same pass come out in definition order among themselves, so check pass-mates before
  inventing a rule** (aud78). CameraColDetAndReact alone at its DWARF place (16281) came out a pass too late, with 7
  out of place, and cm2 read that as "held to pass N, out after pass N+1". The cause was its fourth-pass companions:
  Process_Fixed (5548), IsItTimeForNewcam (11450) and TryToStartNewCamMode (15331) sit at the end of our file. With
  all four at their DWARF places, ColDet came out last in pass 4, after TryToStartNewCamMode, as at 520190. .data and
  .bss n-LIS were 0 and 0, but CIdleCam::Process (PC-only, so no DWARF place) came out early and the Camera keys
  broke. #4181 therefore keeps ColDet right after TryToStartNewCamMode (Camera.cpp:9692), with its pass-mates. The
  "N+2" rule shouldn't be relied on.
- **Bisect a held body before naming the inline** (hin). fwd's inline names were wrong for 6 of the 9 header-inline
  holds. World's TriggerExplosionSectorList was held by `CColBox box;` (World.cpp:1407), not GetBoundRadius.
  Writing GetBoundRadius out left World at 3.

Kits: `~/.cache/gtasa-pc/fm/fwd/kit` (fwdscan.py, libord.py, dwlines.json with libGTASA's decl_lines per CU),
`fm/imp/kit/cc.sh` (scratch compile, prints `.text` order), `fm/cam/fwd/kit/cm.py` (item moves with try-func and
data scoring).
