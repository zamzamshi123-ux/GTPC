# A backed precompiled-header payment is a home move into it of something PC has, paid down with declarations nothing defines

Family: tools

**Symptom:** a backed fix changes a fragile unit's count keys the wrong way and needs a small payment, say +2, that
must reach every unit alike. Only declarations of things PC has may be added as a payment (maintainer, 2026-11-23;
docs/decompiling.md, the precompiled-header paragraph at :3761). A search for declarations libGTASA's DWARF has and our
headers lack finds nothing PC has, so the payment looks impossible. #4061's last site was in this state: dropping
Android's bool from `CShadows::RenderStaticShadows` and `RenderStoredShadows`
([11-25-1543 (stand-in)](2026-11-25-1543-a-stand-ins-signature-is-read-from-the-exes-call-sites-so-fix-the-home-declaration-and-price-the-dropped-parameters-in-the-fragile-units.md))
is -2 in every unit that reads Shadows.h, which took Camera.cpp's gHCM from 8 to 6, below 51a740's floor of 7. Every
unit's room allowed +2 after #4144
([11-24-1647 (rooms)](2026-11-24-1647-after-4095-four-fragile-units-have-no-upward-room-and-camera-has-two-symbols-downward-so-a-change-to-a-shared-header-has-to-be-measured-on-every-unit.md)).

**Try:** move a class or declaration PC has into the precompiled header, at its home, and pay the move down to the
shift you want by leaving out declarations PC doesn't have. cs2 (#4149, 2026-11-25; kit `~/.cache/gtasa-pc/fm/cs2/k/`)
paid #4061's last site this way, +2 net:

- **+13:** `class CLightFxs`, with its three static data members only, moved from specialfx.cpp into specialfx.h right
  after `CLightFx` (specialfx.h:363-373). That is its home: libGTASA's DWARF declares it at libGTASA's specialfx.h:426,
  after CLightFx (libGTASA's :405) and before CSpecialFX, and Android's specialfx.h has it at :359-371. PC has its
  `.bss` (specialfx.cpp:55, 70 and 82; c7f858, c7c6d0, c7c708) and none of its functions.
- **-11:** five declarations left out, each with a comment where it was: `CQuaternion::Add` and `Subtract` (-3 each,
  Quaternion.h:54-55), `CVector::FromUnitCross` (-3, Vector.h:85-86), `CStreaming::GetMemoryUsed` (-1,
  Streaming.h:135-136) and `CCutsceneMgr::DisableCutsceneShadows` (-1, CutsceneMgr.h:124-125). Each is only a
  declaration in libGTASA's DWARF (no definition, inlined copy or specification DIE, nothing in its `nm`), and PC has no
  matched row, alias, label or asm reference for any of them (aud63, #4151).

Everything in the precompiled header comes ahead of every unit's own keys, so the payment is a uniform +2 for every cl
13 unit, except specialfx.cpp, which had the class already. Keys inside the precompiled header ahead of the edits don't
move: 51b850's CVector::CVector key (Vector.h:11) is above FromUnitCross. Camera.cpp reads Shadows.h ahead of its keys,
so its -2 and the +2 cancel and gHandShaker, gHCM and persistantLampPostPosBirdy stay at 32, 8 and 32 (Init_overlay.cpp
also includes Shadows.h, and its room didn't move). The other fragile units moved +2, which is what wid had predicted
their rooms would take. The rooms after it are in the rooms file.

Why a home move and not a new declaration: cs2's `dwmiss.py` over the 40 headers precompiled.h reaches found 245 DWARF
DIEs ours lack, and none is something PC has (CMirrors is mobile's, 7284b0's Itanium label "CSprite2d::DrawTriangle" is
a wrong IDA name for a matched `CSprite2d::Draw`, and the rest are compiler-made special members). All 25 DWARF enums
there are complete. Every Game function in functions.csv is matched (the 1717 unmatched Game rows are eh_unwind
funclets), so every PC function is declared somewhere already, and an addition PC has can only be a home move of an
existing declaration or class. CLightFxs was the only such class: specialfx.h had left it in specialfx.cpp "until its
32 symbols can be paid", but with its data members only it costs 13.

The removals follow the documented rules. docs/decompiling.md's "Negative payments" paragraph (:3163, rmd) allows
taking out a declaration of a function or datum PC doesn't have to pay for a change, and the paragraph above it says
that removals of what the original lacks can pay for what it has. The maintainer's 2026-11-23 rule limits what is
ADDED. The maintainer merged the same kind of removal in #4106, #4122 and #4144
([11-25-1706 (left out)](2026-11-25-1706-a-dwarf-only-declaration-nothing-defines-can-be-left-out-to-widen-a-room-as-well-as-put-in-to-pay-for-a-move.md)).
aud63 also checked where the five came from: Almamu's #2500 and #2465 (DWARF-parity declarations) and the from-source
#905 and #509. None had been added as an earlier count payment, so removing them undoes no payment for PC content.

Costs measured with il-dump on Camera.cpp: a class with three static data members, one an array of a class type, 13; a
body-less member function 1, plus 1 per parameter, named or not (renaming a parameter or dropping its name is 0);
`CLightFx::DrawQuad`, with 29 parameters, 30. Left in the pool for the next payment, all body-less, declared by libGTASA
and with no PC copy: `CVector::Eq(const CVector &, float)` -3, `CAESound::SetHeadroom` -2 (ahead of AESoundManager's
4e6f60 key) and `CLightFx::DrawQuad` -30. `CStreamingInfo::SetNext`/`SetPrev` (-4) aren't in it: libGTASA defines them.
Template members (Pool.h, LinkList.h) cost once per instance, so leave them out of a payment.

**Issues:** #4061: closed by cs2's #4149 (same bytes; every gate green, cwprobe `--full` with every fragile function at
0). aud63's audit (#4151, comments only) found it sound and corrected specialfx.h's DWARF line cites for CLightFx and
CLightFxs (they had said :269-289 and :291-302).
