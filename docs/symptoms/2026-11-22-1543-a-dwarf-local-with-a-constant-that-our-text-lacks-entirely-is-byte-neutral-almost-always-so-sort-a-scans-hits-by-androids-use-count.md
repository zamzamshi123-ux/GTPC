# A DWARF local with a constant that our text lacks entirely is byte-neutral almost always, so sort a scan's hits by Android's use count

Family: locals

**Symptom:** libGTASA's DWARF has a local with a `DW_AT_const_value` or a location list that starts with a constant,
and our function has no local of that name at all. Earlier scans missed them: they compared r15c splices (which
compile Android's text, where most of these are declared) or looked only at no-location variables. Android had
declared most of them, often with an "unused" note, and PC's text had never taken them.

**Try:** scan by name and declaration line over every mapped function, then declare the constant ones first. nol6
(#3814; `~/.cache/gtasa-pc/fm/nol6/kit/scan.py`, mangled-name DWARF, no splice) compared 12,778 functions and
counted a name declared at N distinct DWARF lines as needing N declarations in ours. It found 1,477 items in 704
functions (`fm/nol6/scan-all-items.tsv`): 963 missing, 340 possibly renamed (ours has a local the DWARF lacks), 108
already noted in a comment, 56 statics and 10 count differences; by kind 758 located, 471 with no location, 227
constant and 21 addresses. nol6 declared 59 unused constant locals in 36 files at their DWARF line and scope, each
initialised to its constant
([11-21-1657](2026-11-21-1657-an-unused-locals-constant-dwarf-location-is-its-initialiser-when-nothing-else-assigns-it.md)),
and 59 of 60 tries kept the bytes under cl 13 (`TimeForFlash = 1500` at Frontend_PC.cpp:838 and :1428,
`bDrawFXAsStrips = true` at PostEffects.cpp:1639, `bSimultaneousFire = true` at Vehicle.cpp:6064, ...). The one that
didn't: CWeaponEffects::Render's `float m_fSpread = 1.0f` (DWARF 385) at its else block's start is 10 bytes off from
+a10, so a declared local can still renumber cl's symbols in a big function. nol6 left a plain note there, which
rct (#3820) made a FAKEMATCH (#3818) tag: PC's bytes don't exclude the local, so it isn't RV (WeaponEffects.cpp:214 (at fe4814f6f)).

Sort the rest by how often Android's text uses the name before trying any. One that Android uses more than once
usually means mobile code PC lacks, or a use PC folded away, and needs evidence per site from the rows (nol6 left 86
such constant items). Leave out names Android uses only in mobile features, bodies PC rewrote, and the count-fragile
units' items until they're priced (24 constant items in Camera.cpp and the other fragile units). The 509 located and
291 no-location missing items are the next leads: 370 have an Android declaration used at most three times, which
is what streaming's named copies looked like
([11-22-1543](2026-11-22-1543-a-located-dwarf-local-holding-a-call-result-our-text-indexes-with-directly-is-a-named-copy-pc-folded.md)).
Take those file by file with the rows.

**Read the whole location list first (nol8, #3825).** nol6's scan kept only a list's first entry, so 21 of the 110
constant candidates nol8 took up turned out to hold two values (`constu 0 | constu 1`, CCam::Process's Multiplier
`0 | 0.895f`). Such a local is a live variable, set on some path and read, and needs a named form, not an unused
constant: libGTASA's CEventGroup::Add `bAcceptEvent` (EventGroup.cpp:68) is 1 then 0 over two ranges. Those 21 are
leads in `~/.cache/gtasa-pc/fm/nol8-result.txt`. Of the rest, nol8 declared 32 in 19 files, the same bytes:

- **in the count-fragile units, priced first** with crX's cwpredict and kept: Process_FollowPed_SA's
  `bIsGettingIntoCar`/`bProcessedIdleCam` and CCam::Process's `FrontX`/`FrontY` in Camera.cpp, carctrl's
  `RequiredDistance`, shopping's two, TaskAttack's three, and ControllerConfig's `CurrentPedState`
  (ControllerConfig.cpp:787), which cwpredict called UNKNOWN (37 literal keys +1) and try-func and cwprobe kept. A
  function-local declared below a unit's keys moves no key
  ([11-21-0531](2026-11-21-0531-a-count-fragile-function-sees-only-the-symbols-ahead-of-it-so-pads-after-it-do-nothing-and-moving-a-declaration-past-it-is-a-lever.md));
- **with Android's use where the use is shared code:** ModelInfoAccel's `sizeRead`/`sizeWrite` (const 41100) passed as
  the count (ModelInfoAccel.cpp:35-36), DoTailLightEffect's `colG`/`colB` passed to RegisterCorona, and
  CTheScripts::Process's `bBreakOutDueToSingleStep` in Android's `while (pCurrent != NULL &&
  !bBreakOutDueToSingleStep)` (script.cpp:3975, 3986 (at 6621b8cec));
- **DWARF-only** (Android doesn't have them either): UpdateCameraWeaponModes' `CurrentPlayerWeapon`,
  GetMapRegionPlateDesign's `plateDesign` and StartAttractorScriptBrainWithThisName's `loop`.

One moved the bytes: CPickups::DoPickUpEffects' `bool bDoLightEffect` (const 1, DWARF 2147, between Distance and
bShine) is 8 bytes off from +258 at all six positions tried. A spill slot moves from `[esp+0x10]` to `[esp+0x14]`
with no store added, so it's tagged `FAKEMATCH (#3818)` (pickups.cpp:593 (at 6621b8cec)), not RV
([11-22-1800](2026-11-22-1800-pcs-bytes-rule-a-dwarf-local-out-only-when-cl-13-would-keep-it-at-every-place-its-scope-allows.md)).
An empty-range list is another trap
([11-21-1657](2026-11-21-1657-an-unused-locals-constant-dwarf-location-is-its-initialiser-when-nothing-else-assigns-it.md)).

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form that libGTASA or Android contradicts needs no FAKEMATCH tag, and the tags here that rest only on that are
history. The evidence is still how to read what the original wrote.
