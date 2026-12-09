# 2026-11-23: symptoms from the gvm, rck, rsw11, aud33, cro and lds19 passes (doc36)

**Done:** I wrote up the rules from gvm #3933, rck #3935, rsw11 #3940, aud33 #3941, cro #3944 and lds19 #3946 that no
symptoms file had yet. All six are merged, and main is b4cff6fe7. I re-read every libGTASA row I cite with
`tools/lines.py --cols` in ../gtasa-android: boat 577/595/694, script10 3696/3701/3702, DropEntity 1217/1243-1245,
darkel 528/539, CopInCar 2609, ShinyTexts 2274-2276 and FreeUpParticle 953. I re-read every location list and DIE line
with rck's `vloc.py`: FreeUpParticle `done`, DoTailLightEffect `colR`/`colG`/`colB`, Process_M16's offsets,
LoadVehicleObject's wheel locals, CTimeCycle::Initialise's `fDirLightMult`, ChooseModel's `Gang`, PlayFootSteps'
`fVolume`, ProcessCurrentString's `FirstWord`, and the two script commands' locals. I also checked `m_pPedIntelligence`
and `m_pEntLockOnTarget` with `llvm-dwarfdump`. I ran vloc on rck's own splice objects (`fm/rck/cc/`) to check the
chained-assignment DIE order. Our lines are cited as they are on main a0b46105a, which I merged in after writing. #3947-#3956 landed meanwhile, and
swi (#3956) moved boat.cpp's and darkel.cpp's lines and lbl (#3954) TaskPlayer.cpp's, so I re-pointed those cites,
doc35's two boat.cpp cites in the getter file among them. I also added
swi's `CBoat::PreRender` (row 415, a one-case switch on `GetModelIndex()`) to the switch file as the getter side of
aud33's rule.

New files, all in locals:

- [11-23-1432, a constant initialiser whose range starts at the declaration is free unless the address escapes](../symptoms/2026-11-23-1432-a-constant-initialiser-whose-range-libgtasa-starts-at-the-declaration-is-free-under-cl-13-unless-the-locals-address-escapes.md)
  is cro's scan. It covers the 14 functions it landed, the program-point check (Process_M16, DIEs 5905/5906 from
  +0x2a), the two sscanf RV notes, and ChooseModel's `Gang`, where equal offsets didn't separate the forms.
- [11-23-1432, a const_value 0 on a flag assigned a call's result is a dropped range](../symptoms/2026-11-23-1432-a-const-value-0-on-a-flag-assigned-a-calls-result-is-clang-dropping-the-range-and-a-0-then-1-list-can-be-a-literal-true-store-or-b-equals-x-or-y-so-splice-before-converting.md)
  is rck's FreeUpParticle. It qualifies 11-15-1519's "a single const_value means never set".
- [11-23-1432, the DWARF can put a script command's address-passed local where cl 13's frame can't have it](../symptoms/2026-11-23-1432-libgtasas-dwarf-can-put-a-script-commands-address-passed-local-in-an-inner-block-where-cl-13s-frame-needs-it-at-the-cases-top.md)
  is lds19's two #3818 tags. They show that 11-13-1426's frame forms match but aren't the original's text.

Extended rather than duplicated:

- 11-23-1237 (getter against member) got gvm's seven sites, the implicit-this caveat, and PlayerControlFighter's
  per-site costs. It also got rsw11's rule: after settling a site, re-run icl's miss/extra lists (script10 3702's
  GetRwObject record). Its DropEntity lead is now lds19's landed `= CVector(...)`.
- 11-21-0401 (DW_AT_accessibility) got gvm's rule: a protected member read from another class isn't the original's
  text. `m_pPedIntelligence` is protected at Ped.h:670, and `m_pEntLockOnTarget` is public at Ped.h:770. A
  member-spelling splice also needs `-fno-access-control`.
- 11-23-1015 (declare locals) got rck's chained-assignment DIE order, rsw11's residual of a type's width (ShinyTexts),
  and lds19's round 3 (fVolume, CarGeneratorIndex, and the FirstWord splice that contradicts its DIE line). It also got
  a note that cro gave `AngleWeAreAt` its `= 0.0f`.
- 11-20-1528 (one-case switch) got aud33's coast-guard switch. The load column matters there, not only the compare's.
- 11-20-2202 (re-sweeps) got rsw11's `rowset.py`, its miss/extra listing and `cover.py`.
- 11-22-1543's flag-loop bullet now links rck's landed form.

**Learned:** gvm's result gives PlayerControlFighter's costs by its branch's line numbers (888/928 against
946/969/1012/1034). Mapped to the tags on main, "the first two" are GetPedIntelligence at 1022 and
GetWeaponLockOnTarget at 1072, not the two GetPedIntelligence sites. The second of those, 1219, is one of the four that
cost 6 bytes. In DoTailLightEffect, rck's splice objects don't contain Android's initialisers. The base text declares
`colR, colG, colB` bare, so "Android's own text" is the right phrase for the fifth variant. libGTASA lists
`lightIntensity` (10778) ahead of the 10777 trio, which is the first-dbg.value rule at work too.

**Decided:** aud33's switch-against-if rule was already in 11-20-1052 and 11-20-1528. I added only the load-column side
and the non-returning one-case switch, to 11-20-1528, and left the getter side in 11-23-1237. cro's
initialiser rule and rck's flag rule get files of their own, because each qualifies a folded file (11-15-1519) that
can't be extended. lds19's frame finding gets one as well, because it overturns a folded file's form (11-13-1426).

**Next:** the leads these passes left. cro's `cand1.txt` and its 285 locals that Android's compile has no constant
entry for. rck's ShinyTexts `CurrentType`/`Alpha` (const 255) and FreeUpParticle's 953:15. lds19's script.cpp x4/y4
(3073/3074), zonecull's Vec operand order and clouds' `fDist`. The FirstWord move waits until the difference elsewhere
in Android's text is found.
