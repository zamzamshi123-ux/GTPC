# 2026-11-23: symptoms from the aud36, rol3, tal2, cro4, shp3, ivm and spl passes (doc39)

**Done:** I wrote up the rules from aud36 #3969, rol3 #3970, tal2 #3971, cro4 #3973 and shp3 #3974, and from two
passes with no PR: ivm's measurement on #3962 and spl's re-splice audit. All five PRs are merged. shp3's #3974 was
still open when I began, so I first read it from its head 1d357a4e5. It merged while I worked, and I then merged
origin/main (last d2eb199e5) and re-read every line of ours I cite on that tree, with the enclosing function checked.

I re-read every libGTASA row I cite with `tools/lines.py --cols` in ../gtasa-android (outputs in
`~/.cache/gtasa-pc/fm/doc39/lines/`):

- ImproveNearClip 17271/17302/17304/17308/17312-17316, RenderExtraPlayerShadows 4191:53 (rol3);
- ProcessCommands1400To1499 1403-1407 and 1601-1605 with the line-0 z store (aud36's temp_float check);
- CShadowCamera::Create 70-102 and its line-0 tail, ProcessNitro 10567 and its line-0 stores, DrawControllerSetupScreen
  816-821, ResolveReferences 396:20 (tal2);
- WeaveForObject 4807:16, WeaveForPed 4656:16, GenerateEmergencyServicesCar 12169/12174, GetWeaponRadiusOnScreen 2374,
  CTheZones::Init 125/126/130, WarpGangWithPlayer 1675-1684, SitIdle 1502/1506, KillPedWithCar 838/839, watercannon
  220-223 (cro4);
- AddAnimationAndSync 410/416, RemoveHead 314/318/326/343, GotoNext/PreviousEntryExit 789/792 and 813/816,
  CStuntJumpManager::Update 370-414, IsRespondingToEvent 78-95 (shp3);
- the six keyword-column compares aud36 checked (boat 415, SetDownTime 597, Dive 2653, ScanForEventsNow 3711, fx 1085),
  and StreamRequiredAnims 614/616/624 for aud37's change, which tal's file now mentions.

I re-read every location list and DIE line with doc38's `bvloc.py` (`vloc-all.txt`, `vloc-2.txt`), and
AddAnimationAndSync's abstract DIE (404) by hand, as the tool prints `@?` for a local that only has an abstract origin.
I re-ran vlt's `vloc.py` on shp3's five IsRespondingToEvent objects, and read their sizes with `llvm-nm -S` (84, 86, 86,
88 and Android's 84). PC's font bytes at 71a24c were read with objdump from deps/compact.

New file:

- [11-23-2046, a line-0 tail's copies go where the rows leave their lines](../symptoms/2026-11-23-2046-a-line-0-tails-copies-go-where-the-rows-leave-exactly-their-lines-one-guard-per-test-both-arms-for-a-store-the-false-path-runs-and-an-ours-only-line-0-store-is-statement-order.md)
  (flow) holds tal2's three placements, the kinds of ours-only line-0 runs that aren't source shapes, and the
  ResolveReferences lead. tal's file links to it.

Renamed and corrected:

- 11-23-1432, the const_value 0 / 0-then-1 file, now says a 0-then-1 list can be a literal `= true` or `b = (x || y)`.
  Its old title said a 0-then-1 list is a literal true store. IsRespondingToEvent's list comes from the `||` arm and
  the other arm's literal stores, and the literal forms change r15c's code. The two links to it (11-22-1543 and
  doc36's journal) are updated.

Extended:

- 11-23-1635 (same-typed locals): rol3's ImproveNearClip, its tag and cpy's later landing, the three artefact kinds,
  and aud36's temp_float z-store check.
- 11-23-1817 (a row on a local's DWARF line): shp3's five functions, the copy/cast range rule, the member-call column,
  and a pointer to the corrected 0-then-1 file.
- 11-23-1432 (constant initialisers): cro4's round (the `#include` prelude, the four shapes, the placements and plain
  initialisers, the leads), and aud36's re-run trials for fLinearSpeed (scheduling, so the tag holds) and
  PreviousColourTokenUsed (PC's store place, so the RV note holds).
- 11-23-1635 (lbl's goto file): aud36 found Steam's RestorePedAnimations at 45fb50, and VC10 gives it for both forms.
  The file had said there was no Steam pair. The LoadScene trial re-ran the same.
- 11-23-1635 (switch keyword's column): aud36's check that swi2's `||` reading fits none of swi's sites, and rvs's
  landing of StartFrenzy.
- 11-23-1817 (file-local inline body): ivm's cost measurement for the in-class body, and aud37's Sprite.cpp tag.
- 11-19-2311 (the splice test): spl's parent-text comparison, the `#define`/`#undef` bridge, region splices,
  alignment mapping, and the rule that a list unchanged without the site's change doesn't back it.

**Learned:**

- rol3's PR says `furthestClip`'s range "ends before the 17302 compare". It actually covers that compare: the range is
  [+0x2b2,+0x2c4), from right after its product on 17271:56 through 17302:8's `vcmpe s0, s2` to 17304's `vorr d1, d0,
  d0`. I wrote what the list shows.
- aud36's "the line above the compare has no row" for swi2's reading isn't true of darkel, whose 900 row is the if's
  own load. That was the evidence for its braced if/else. I wrote the per-site facts instead.
- shp3's IsRespondingToEvent "0-then-1 from `b = (x || y)`": the 1 range starts after the else arm's literal select
  (85:68) and covers the `||` arm too. So the list doesn't come from the `||` alone. What settles it is that ours
  reproduces it and the literal forms change r15c's code. The correction says that.
- The cast-costs-a-symbol rule is written as rol3's measurement at one site, as asked. cpy's #3979 merged during this
  pass with a general cast table, and that is for the next pass.

**Decided:**

- tal2 got its own file. It answers the question tal's file leaves open, where the copies go, with three placement
  rules. The other passes refine existing files, so they went into those.
- I renamed the 0-then-1 file rather than only adding a correction, so its file name and title no longer state the
  wrong rule. aud36 did the same with doc37's switch file.
- Stale cites in files I touched were re-pointed to main d2eb199e5. These were carctrl.cpp, font.cpp, darkel.cpp,
  Vehicle.cpp, Camera.cpp, Sprite.cpp, occlusion.cpp, TaskBasic.cpp, TaskPartner.cpp, TaskGoTo.cpp, Physical.cpp and
  VisibilityPlugins.cpp, after #3975-#3988.

**Next:** for the next docs pass, cpy #3979 (casts as a count payment: the cast table, CHandShaker's twitch), aud37
#3981 (StreamRequiredAnims' wrapping test, the Sprite.cpp tag, the audit of #3963-#3971), rvs #3980 (RV notes
re-tested: StartFrenzy, Resume, bPlayerInAir, the passenger `f`, GetCameraAvoidVehicle), lds20 #3976 (BytesRead, the DN
destructor macros, the Multiplier tag), pvl #3975, fmo2 #3977, fmo3 #3984, flt #3982, i3324 #3986 and #3987, i3473
#3988, and the hdr and lnk6 passes (#3905, #3978).
