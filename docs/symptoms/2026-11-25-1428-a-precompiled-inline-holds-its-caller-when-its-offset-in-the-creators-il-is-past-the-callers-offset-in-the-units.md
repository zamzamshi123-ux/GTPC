# A precompiled inline holds its caller when its offset in the creator's IL is past the caller's offset in the unit's

Family: tools

**Symptom:** a function that inlines a precompiled header's inline comes out after every other function of its unit
(under `/O2`, at the end, not once the inline is ready), while another unit calls the same inline in place. In a small
unit the header's first inline is enough to hold the first function (credits.cpp's Start, Stop); in a large one only
the inlines far down the header do (pch5, #3750, on a6a3dcc0c).

**How it works:** cl 13's C2 compares two offsets in two different files as if they were one:
- *The inline's:* the `.pch` is the `/Yc` compile's `ex` file (its IL), with the header written over the first 0x438
  bytes. A compile that isn't `/Yu` starts its `ex` with a reserve record (`5b 80 38 04`, then zeros to 0x438), and the
  header's inline bodies follow in the header's order, every body, called or not. All 417 of the game's `.pch` records
  sit at the offsets a plain compile of `precompiled.h` gives them in its `ex` (Timer.h's GetTimeInMilliseconds 0x454,
  CMaths::Cos 0x2935, CAnimBlendSequence::GetNumKeyFrames 0x7d35, the last at 0xe4eb).
- *The caller's:* its record's offset in the `/Yu` unit's own `ex`, which has no reserve and starts at 0, with the inline
  bodies of the headers the unit parses itself first.
- The caller is compiled in place if each precompiled inline it inlines, and each one those inline in turn, starts below
  its own offset, and is held to the end otherwise. The held ones come in definition order, and after them those held
  for the unit's own later functions. Scratch pair: the creator's get1 record at 0x43f, a caller at 0x438 is held and one
  at 0x492 isn't. On the game, scratch `waits.py` (each own function's `ex` offset against the `.pch` offsets it reaches)
  names exactly the end-of-unit tail of Matrix.cpp (9), AnimBlendSequence.cpp (7), AnimBlendHierarchy.cpp (5),
  AETwinLoopSoundManager.cpp (7), Quaternion.cpp (7) and credits.cpp (1). AnimBlendNode.cpp's 5 that inline
  GetNumKeyFrames and GetKeyFrame are held too, as the original has them, with the definitions in Android's order.
- Under `/Od` the inline's own copy comes out where the unit's IL passes its offset, which is what pch3's
  "after 13 one-line functions" measured (docs/symptoms/2026-11-23-0222-*). Under `/O2` a held caller doesn't come out
  there: it waits to the end.

**What the `/Yc` unit can't change:** anything above event.cpp's `#pragma hdrstop` comes after the forced include, so
after every header inline, and the reserve doesn't move. In the scratch pair none of these moves an offset or the order:
calling the inline or taking its address in the creator, classes or functions there, `#pragma auto_inline`,
`inline_depth`, `inline_recursion`, `optimize`, `intrinsic` or `function` around the header, the creator alone compiled
`/Ob0`, `/Ob1`, `/Od`, `/Os` or `/Gy-` (measured only). `/YX`'s second run makes the header again, and it holds in the
same way. The offsets come from what the list holds and in what order.

**Try:** for a held function, `deficit = the reached inline's .pch offset - the function's ex offset` says how much more
IL its unit would need ahead of it (pchmap.py and waits.py in scratchpad/pch5, backed up to
~/.cache/gtasa-maintainer/pch5/). A deficit of a few hundred bytes is in reach of one header's inline bodies. credits.cpp
is short by 916 bytes, but Android's two extra includes there are mobile-only (MobileMenu.h, TouchInterface.h). pchm's
17 units are short by 0.2 to 42 KB, and their Android includes are ours.

**Since then** (round 17, 2026-11-28): the hold spreads. Any body that inlines a held body waits too, at any depth and
from any offset, while a body that only calls one waits only if the callee is an out-of-line function of the unit that
waits itself. CAESound() → CVector() holds every audio entity constructor in AudioEngine.obj and AEVehicleAudioEntity.obj
(hld4's and aud128's black boxes h1-h7, and #4320:
[the CAESound file](2026-11-28-1157-a-held-body-holds-every-body-that-inlines-it-so-caesound-holds-each-audio-entity-constructor-and-a-destructor-that-only-calls-doesnt-wait.md)).
hld5's whole-program predictor adds forward calls to the rule and gets our order right but for 1,697 of 24,810
functions
([the predictor file](2026-11-28-1157-hld5s-whole-program-hold-predictor-p-f-s-puts-our-order-right-but-for-1697-of-24810-functions-and-a-call-to-a-waiting-out-of-line-function-waits-too.md)).
Its bounds put fluff's and WeaponInfo's first records below the 0x438 reserve
([the reserve file](2026-11-28-1157-fluffs-and-weaponinfos-first-records-sit-below-the-pchs-0x438-reserve-so-no-pch-that-holds-cvector-or-cmatrix-keeps-them-in-pass-1.md)).
