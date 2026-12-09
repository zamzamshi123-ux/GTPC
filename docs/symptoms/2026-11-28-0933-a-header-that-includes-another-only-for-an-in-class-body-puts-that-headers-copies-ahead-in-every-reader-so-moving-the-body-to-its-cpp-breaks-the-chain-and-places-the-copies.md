# A header that includes another only for an in-class body puts that header's copies ahead in every reader, so moving the body to its .cpp breaks the chain and places the copies

Family: calls

**Symptom:** a reader keeps one header's copy ahead of another's, against the original's run, and no include line in
the reader explains it. It comes from a header the reader includes for something else. Events.obj on main 05fc11ddc:
CPools::GetEventPool (Pools.h) came out at 4abd40 and CPedGroupIntelligence::GetCurrentEvent (PedGroup.h) at 4abd50.
The original has GetCurrentEvent at 4abf70 and GetEventPool after it, at 4abf80. The chain was:

- PedGroup.h:6 includes PedAttractor.h, for CPedTaskPair (#2500).
- PedAttractor.h included Pools.h, for the bodies of CPedAttractor's `operator new` and `operator delete`, which were
  in the class:

  ```cpp
  // inline here: the manager calls the pool's New, and the deleting destructors inline its Delete
  static void *operator new(size_t nSize) { return CPools::GetPedAttractorPool().New(); }
  static void operator delete(void *pVoid) { CPools::GetPedAttractorPool().Delete((CPedAttractor *)pVoid); }
  ```

So every reader of PedGroup.h parsed Pools.h first, and no reader could put Pools.h after it. evh4 (#3750
[7234928922](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7234928922)) found the chain while
trying PedGroup.h out of Events.h's tail, which was the open item of
[doc68's Events.h file](2026-11-28-0514-events-hs-place-in-eventhandler-cpp-and-its-own-tail-follow-the-originals-copy-runs-and-three-include-prs-took-seq3-from-424-to-342.md).

**Try:** look for where libGTASA defines the body that needs the include. If it's the .cpp, define it there, and the
header no longer needs the include. libGTASA's DWARF declares the two at PedAttractor.h:74-75 and defines them at
PedAttractor.cpp:523 and :530 (libGTASA's lines). Both are strong `T` symbols in armeabi-v7a and arm64, so they're
plain definitions, not `inline`
([doc67's binding file](2026-11-28-0151-libgtasas-symbol-binding-decides-a-cpp-definitions-inline-spelling-a-strong-t-symbol-is-a-plain-definition-and-a-weak-w-one-an-inline.md)).
evh5's #4314 (merged as 0427f2780) did this:

```cpp
// PedAttractor.h, no Pools.h
static void *operator new(size_t nSize);
static void operator delete(void *pVoid);

// PedAttractor.cpp, after AbortPedTasks (src/Game/Peds/PedAttractor.cpp:449-457)
void *CPedAttractor::operator new(size_t nSize)
{
    return CPools::GetPedAttractorPool().New();
}
```

Then, in the same PR:

- **Events.h's tail** loses PedGroup.h (evh4's trial).
- **Events.cpp** includes PedGroup.h and then Pools.h right after TaskCollisionResponse.h (Events.cpp:45-51), as the
  original's run has them: TaskCollisionResponse.h's copies at 4abf10-4abf40, the precompiled CWeather::IsRaining at
  4abf50, then GetCurrentEvent at 4abf70 and GetEventPool at 4abf80.
- **The readers** that used the tail include PedGroup.h right after Events.h. script8 and script11 are backed by their
  runs: script8 has Events.h's 48e1b0.., then SetGroupCreatedBy 48e350, then TaskSecondary.h's 48e360. TaskPartner
  and TaskPolice need it only to compile, as TaskSeekEntity.h's `CTaskComplexSeekEntity<T>::ControlSubTask` uses
  CPedGroups.

The two operators' own copies moved too. On main they were inline copies at 5eaf10/5eaf20. Now they're
PedAttractor.obj's own functions, at the original's **5eafd0/5eafe0**, after HasEmptySlot 5eaf10 and AbortPedTasks
5eaf60. So cl's own functions went from 11744 to 11746, both of the new ones in place.

Measured by evh5 on main 25d06b28e, and reproduced exactly by aud124 (#3750
[7235962022](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7235962022)):

| | main | #4314 |
|-|-|-|
| seq3 | 332 | **326** (Events 4 → 2, PedAttractor 5 → 1, nothing else) |
| `.text` in place | 0x3fa863 | 0x3fa9cd (+0x16a) |
| strict: at the original's address | 18400 | 18416 |
| strict: byte-exact | 16107 | **16126** (19 gained, 0 lost) |
| pairreg | | 4 fixed, 0 regressed |
| own out of place, objects at address, `.rdata` | 16, 783, 0x47a82 | the same |

The 19 gained are 4abf70, 4abf80, 5eafd0, 5eafe0 and PedAttractor.obj's run from 5e9540 to 5ed750. No `.bss`,
`.CRT$XCU`, `.data` or `.rdata` section differs in any object. 18 readers' `.drectve` lose
`/DEFAULTLIB:"libcpmt"`, as they no longer reach `<vector>` through Events.h, PedGroup.h and PedAttractor.h. The
image's bytes don't change. Moving the body to the .cpp also changed the count of every reader of PedAttractor.h
([doc67's hdm file](2026-11-28-0151-a-header-body-moved-to-its-cpp-takes-its-symbols-from-every-reader-so-each-move-frees-count-room-and-shifts-it-between-units.md)),
and PedGroup.cpp had to pay for it
([the next file](2026-11-28-0933-an-include-block-placed-by-a-count-sweep-is-honest-but-not-evidence-of-the-originals-place-so-whether-it-is-steering-is-the-maintainers-call.md)).
The rooms moved (cwprobe `--full`, joint, against 14af282ad, which #4310-#4313 don't change):

- gangwars -12..+32 → **-31..+0, so no upward room**;
- train -22..+32 → -31..+17, Init_overlay -18..+32 → -31..+7;
- TaskPolice -0..+32 → -20..+32, EventHandler -5..+32 → -24..+30, AEPedSpeech -4..+32 → -17..+32;
- TaskAttack -31..+30 → -31..+21.

**A drop in `.text` in place can be a chance match lost.** evh4 tried the tail drop alone first, and it didn't land.
seq3 went 339 → 338, but `.text` in place went 0x3fa1ad → 0x3fa1a6, which is 7 bytes fewer. On main, Events.obj's run
from EventHandler.h's copies to TaskCollisionResponse.h's sat +0x40 off the original. That put
CPedIntelligence::GetStaticCounter (the original's 4abe90) at 4abed0. 4abed0 is where the original has
GetMaxNumRespectedFriendsToInform, and the two have the same bytes, pointers aside, so link7 counted it as in place.
At +0x20 that chance match was gone. It's the same artifact as the identical getters of
[doc68's strict file](2026-11-28-0514-a-strict-text-check-compares-each-function-at-its-own-address-byte-for-byte-with-pointers-resolved-by-name-and-catches-identical-getters-of-a-shifted-block-counted-in-place.md),
seen from the other side: a shift can lose bytes that were never in place. evh4's `inplace.py` (zsrv's scratch
`fm/evh4/kit/`) splits link7's test per input section over an address range, and that showed it. evh4 modelled
breaking the chain as a net -2 more (Events 1 → 0, PedGroup 2 → 1), with 4abf70/4abf80 at their addresses, so the
7 bytes would come back. It said to land the tail drop and the chain break together. #4314 did, and it measured
+0x16a.

So, before rejecting a move for a small `.text` loss, check the functions at their own address (strict.py or the
map). Those can't count a chance match.
