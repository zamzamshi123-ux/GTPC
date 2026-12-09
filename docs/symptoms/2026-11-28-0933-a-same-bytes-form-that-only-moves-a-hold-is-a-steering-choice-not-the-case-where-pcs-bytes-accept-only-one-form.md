# A same-bytes form that only moves a hold is a steering choice, not the case where PC's bytes accept only one form

Family: calls

**Symptom:** a copy is held to the end of pass 1 in ours and isn't in the original, and a form that differs from
Android's gives the function the same bytes and puts the copy at the original's address. It reads like the
maintainer's 2026-11-27 ruling (#3296
[7212981592](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7212981592)): "where mobile can't
tell two forms apart and PC's bytes accept only one, PC's form is the original's", accepted with an (RV)-style note.
hld3 found one (#3750 [7236702796](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7236702796)).
CAEAmbienceTrackManager's constructor is in its class, and it calls Reset(), as Android's does
(src/Game/Audio/AEAmbienceTrackManager.h:51-55):

```cpp
CAEAmbienceTrackManager()
{
    m_nHardwareClientHandle = -1;
    Reset();
}
```

Reset is defined later, in AEAmbienceTrackManager.cpp. A call to a later-defined function holds its caller, so our copy
comes out at the end of pass 1, after CheckForPause. The original's copy is the object's first function, at 4d6c70,
ahead of the destructor and Reset. Its body is the handle's store and then Reset's seven stores, in Reset's order.
Written out the same way (hld3's `fm/hld3/ambience-ctor.patch`), try-func gives the same bytes, and
AEAmbienceTrackManager's copies go 1 → 0:

```cpp
    m_nHardwareClientHandle = -1;
    m_nSpecialMissionAmbienceTrackID = -1;
    m_bOverrideRadio = false;
    m_bLastAmbienceOverrodeRadio = false;
    m_nPreviousAmbiencePlayTimeMs = -1;
    m_nPreviousAmbienceStopTimeMs = 0;
    m_bStartAmbienceAtBeginning = false;
    m_nAmbienceRadioStation = -1;
```

hld3's black boxes on real cl 13 (`/O2 /Gy /GX`, `fm/hld3/t/a1.cpp` and `a2.cpp`) show the mechanism. With the call,
the order is `~M, Reset, F1, F2, M()`. With the stores written out, it's `M(), ~M, Reset, F1, F2`, the original's.

**Try:** don't take it as the ruling's case. The ruling needs PC's bytes to accept only one form. Here try-func gives
the same bytes for both, so PC's bytes don't rule out Android's `Reset();`. Only the hold differs, and with it where
the copy is written. Choosing the written-out form to place the constructor steers a hold. It's the same kind of
question as count-chosen include positions
([the include-block file](2026-11-28-0933-an-include-block-placed-by-a-count-sweep-is-honest-but-not-evidence-of-the-originals-place-so-whether-it-is-steering-is-the-maintainers-call.md)).
zsrv's coordinator corrected hld3's outcome to say so (#3750
[7236727919](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7236727919)). It didn't land, and the
patch stays in scratch as a lead for the maintainer. No other form was measured.

Compare what the same pass did land, #4316 (cd9f04a8d). It moves whole definitions to libGTASA's DWARF order, which is
evidence of the original's text. libGTASA's Events.cpp has CEventPotentialWalkIntoFire's destructor at :6981, its
AffectsPed at :6985 and CEventFireNearby's constructor at :7020, and Android's file agrees. In that order AffectsPed
is held a pass, and lands ahead of `??_GCEventFireNearby` at the original's 4b6890 and 4b6940. FireNearby's
constructor and destructor stay at their 4b1f10 and 4b1f80. seq3 went 318 → 317, and strict byte-exact 16171 →
16174, with 0 lost (aud125, #3750
[7237122122](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7237122122)). So the test is where
the form comes from:

- **A form from libGTASA's text or DWARF that moves a hold** is backed. Land it.
- **A form PC's bytes force**, where Android's doesn't compile to them, is the ruling's case. Land it with an
  (RV)-style note.
- **A form chosen only because it moves a hold or a count**, where Android's gives the same bytes, is steering. Ask
  the maintainer.

hld3 also gave a cause for each of the other 27 unclaimed holds of cen7's census:

- **6 precompiled offset gaps:** CWeaponInfo() 13,284 bytes short, cover's CPointList() 8,885, fluff's CEscalator()
  18,603, watercannon 7,485, IplStore's GetPosition 12,585 and Physical's SetNormal 9,970 (hld3's `kit/reach.py`;
  [11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)).
  These wait on the precompiled header.
- **7 held in the original but not in ours, cause unknown:** AudioEngine's 5 entity constructors (ours holds only
  Script's, through `??_H`), AEVehicleAudioEntity's TwinLoop constructor and cheat's SetOrientation.
- **2dEffect:** in libGTASA's order, forward calls hold exactly the original's pass 2. But RpGeometry2dEffectDestructor
  and PluginAttach aren't held in ours, so own functions go 0 → 2. Dropped.
- **The rest:** Camera's 3 constructors (count-fragile, not tried), hud's 3 (an invented name, IsInRange10To15),
  script12's 2 and Frontend's 2 (the precompiled header), handy (NO_PCH_UNITS), Init_overlay's SetWeaponInfo
  (fragile) and Placeable (imp's known case).
