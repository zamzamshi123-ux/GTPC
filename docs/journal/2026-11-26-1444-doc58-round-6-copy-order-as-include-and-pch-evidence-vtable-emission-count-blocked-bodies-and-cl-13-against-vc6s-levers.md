# 2026-11-26: doc58, round 6: copy order as include and PCH evidence, vtable emission, count-blocked bodies, and cl 13 against VC6's levers

**Done.** Docs for the passes after doc57
([its entry](2026-11-26-1009-doc57-round-5-emission-holds-implicit-col-constructors-vc6-numbering-and-colouring-and-the-readable-local-test.md)),
from s5c (#4189) to s9p. There are twelve symptom files and this entry. mbo is still running, and its findings are
left for the next pass.

| PR | Pass | Issues | Outcome | Audit |
|---|---|---|---|---|
| #4188 (merged) | maintainer | **closes #2167** | #2167's four cache-clearing statics accepted as readable (#3296 Q3), comment only | ana: the precedent reaches neither #2462 nor #2892 (no PR) |
| #4189 (merged) | s5c | #3750 | ClearSpaceForMissionEntity's comment states that it's placed for the score, against libGTASA and PC's passes. Lead: 486840 is probably misnamed | none |
| #4190 (merged) | inc | #3750 | include moves backed by each unit's own copies in 7 units: own plus copies 71 to 43, link7 42. The `.rdata` numbers in the body were wrong | aud81: evidence right for 6 units; the `.rdata` base was a stale log; fix in #4191 |
| #4191 (merged) | aud81 | #3750 | TaskBasic's WaterLevel.h and Shadows.h back where they were: no copies behind the move, identical sections | (is the audit) |
| #4192 (merged) | sch | **closes #2735** | CastShadowEntityXY's plane-z nest of four becomes single product, sum and whole-RHS pairs, plus six in the world transform, with the same bytes | aud82: honest. No nesting, each pair needed alone, plain kinds; columns rule the pairs out (allowed) (no PR) |
| #4193 (merged) | pco | #3750 | precompiled.h's color.h, Renderer.h and shopping.h where the copies put them: P copies 55 to 51 of 346, link7 42 | aud83: moves only, every copy in its run (no PR) |
| #4194 (merged) | vtb | #3750 | CEntityScanner's constructor out of line, so its vtable lands at 86cd40: LINK 7 `.rdata` in place 23.73% to 87.86%. Paid with three in-class GetTimer()s | aud84: the payment's Android evidence is circular, and the copies back it; the other four are tagged in #4196 |
| #4196 (merged) | aud84 | #4195 (new) | the four scanner GetTimer()s left in PedIntelligence.cpp tagged as a count-blocked placement, comment only | (is the audit) |
| #4197 (merged) | phi | #3750 | three in-class member swaps in precompiled headers, as libGTASA and the copies have them: P copies 51 to 48 of 343, link7 42 | aud85: no tag (bodies in their own class); the `.text` -10 is a coincidence undone (no PR) |
| #4198 (merged) | biu | #3750, #4195 | three more count-blocked placements tagged #4195 (Pad.cpp's three, GetUsesCollisionRecords, GetPedDecisionMakerTypeInGroup), comment only. RequestTxd left untagged (a byte block) | none yet |

Passes with no PR: aud80 (#4186's audit: pure reorder, and an include order is one placement the copies allow), ana,
c2b2 (cl 13 against VC6's levers, results on nine issues), cfl (cl 13's cross-jumper, results on five), aud82, aud83,
aud85 and s9p (#4010 explained, posted on #4010).

Counts (`link7.py --compare`):

- #3750 stayed at 42 all round, now of 11736 (CEntityScanner's constructor is an own function since #4194). Own plus
  copies (gml's copyscore, summed game-wide) went from 1153 to 1142 on pco's and phi's measure, and P copies out of order
  from 55 to 48.
- LINK 7's `.rdata` bytes in place: 87.55% on main before #4190, 23.73% after it (a cancelled offset uncovered), 87.86%
  after #4194. Objects laid out as the original's: 306, 307, 308 of 333.
- Issues closed: #2167 (#4188) and #2735 (#4192). #2781 was reopened by the maintainer at 09:16Z. #4195 was opened
  (12:59Z) for the count-blocked bodies.
- Open issues: 31 (gh, 14:44Z), including #4199 (RequestTxd's body in streaming.cpp), which opened at 14:44Z while this
  was being written. There were 30 before it.

**Learned.** One file per finding in docs/symptoms, all from 2026-11-26-1438:

- [*Include order from a unit's own copies*](../symptoms/2026-11-26-1438-a-units-header-inline-copies-inside-its-own-run-give-the-originals-include-order-and-androids-include-lists-dont.md)
  (ups, inc, aud80, aud81). Own-header copies come out in parse order and precompiled copies by `.pch` offset. Only copies
  inside the unit's own run count. Android's include lists took #3750 from 42 to 60.
- [*The precompiled.h order*](../symptoms/2026-11-26-1438-the-originals-precompiled-inline-copies-fit-one-pch-order-but-ours-cant-take-all-of-it-because-our-units-il-is-shorter.md)
  (pco, aud83, phi, aud85). The fitted order violates 124 of 867 pairs against our 303, but costs link7 148, because our
  units' IL is shorter. Three moves and three in-class swaps were free.
- [*Vtable emission*](../symptoms/2026-11-26-1438-cl-13-writes-a-vtable-next-to-the-first-function-that-stores-it-so-an-in-class-constructor-can-misplace-a-whole-rdata-run.md)
  (vtb). cl 13 writes a vtable next to the first function that stores it.
- [*Bytes in place are cumulative*](../symptoms/2026-11-26-1438-link7s-bytes-in-place-are-cumulative-so-two-wrong-sizes-can-cancel-and-the-object-count-is-the-honest-measure.md)
  (aud81). The object count is the honest measure.
- [*Header-inline bodies and count-blocked placements*](../symptoms/2026-11-26-1438-a-header-inline-body-goes-where-the-originals-copies-put-it-and-one-the-count-keeps-out-of-its-header-is-tagged-but-check-androids-provenance-first.md)
  (aud84, biu, #4195). Android's GetTimer() bodies came from our own PC forms (gtasa-android 93f6e70, wave 24), so date
  an Android form with `git log -S` before citing it.
- [*cl 13 against VC6's levers*](../symptoms/2026-11-26-1438-cl-13-numbers-locals-by-first-use-as-vc6-does-but-a-block-scope-renumbers-nothing-a-named-copy-is-propagated-away-and-only-import-time-il-moves-split-members.md)
  (c2b2). First use carries over. Block scope and named copies don't, and only import-time IL moves split members.
- [*cl 13's cross-jumper*](../symptoms/2026-11-26-1438-cl-13s-cross-jumper-ignores-a-do-while-0-unlike-vc6s-so-only-where-a-jump-is-written-threaded-or-starts-decides-the-kept-copy.md)
  (cfl). A do/while(0) is inert, unlike VC6's.
- [*cl 13's scheduler accounting*](../symptoms/2026-11-26-1438-what-each-readable-construct-costs-cl-13s-scheduler-and-temporaries-and-where-a-brackets-temporaries-are-made.md)
  (sch) and [*the bracket test*](../symptoms/2026-11-26-1438-a-pair-that-contains-another-isnt-nested-so-single-plain-pairs-each-needed-alone-pass-the-bracket-standard-even-where-the-columns-rule-them-out.md)
  (aud82). Containment isn't nesting.
- [*The /Yu constant order*](../symptoms/2026-11-26-1438-under-yu-a-units-own-static-consts-come-out-in-definition-order-and-precompiled-ones-after-them-in-reverse-of-first-reference.md)
  (s9p), with the #4010 explanation.
- [*Static copies, VC6 against cl 13*](../symptoms/2026-11-26-1438-vc6-leaves-no-copy-of-a-static-it-expands-at-every-call-and-cl-13-always-leaves-one.md)
  (ana).
- [*The maintainer's rulings*](../symptoms/2026-11-26-1438-the-maintainers-rulings-of-2026-11-26-fakematch-issues-close-only-when-no-tag-is-left-2167s-statics-are-readable-and-script9-was-built-with-the-pch.md)
  (#2781's reopening, #4188, Q2, Q5).

**Decided.** Nothing was tagged or untagged here. The `.rdata` numbers in #4190's body stay as they are, and the
correction is in aud81's comment on #4190 and in the bytes-in-place file.

**Next.**

- #3296 Q2 (#3039's `#define`): the maintainer accepted D3D9CUBEFORMATSET at 10:18Z (comment 7189181318), but the
  macro's comment (main's d3d9dxttex.c:658-662) doesn't record the acceptance yet, and #3039 stays open for the DXT1
  scan's tag. That needs a comment-only touch-up.
- #4195's payment: nine bodies in four places (four scanner GetTimer()s, Pad.cpp's three, GetUsesCollisionRecords,
  GetPedDecisionMakerTypeInGroup) need a backed payment in PedGroup's 5f8180 (-4..+1), ControllerConfig's 52fe10 and
  Stats' 55a780. biu found none among the backed moves. #4195's title still names only the four GetTimer()s.
- The RequestTxd question (mbo, still running; #4199 is now open for it). In Streaming.h, RequestModel (4087e0) is
  119 bytes off, because cl inlines the precompiled body where the original calls the copy at 407100.
- #4010's tools-side alternative, the maintainer's: build script9.cpp alone against precompiled.h minus specialfx.h.
- For the maintainer, both config changes this pass can't make:
  - text.cpp's naming artefact: 69f510, 69f640, 69ffa0 and 69ffd0 are byte-identical and unreferenced. Naming them
    CKeyArray::Unload, CData::Unload, ~CKeyArray and ~CData takes text.cpp from 2 to 0 (inc).
  - config/functions.csv's 486840 `DrawDebugCube`: it is 336 bytes, the size of DrawDebugAngledSquare (486990), and
    the empty cubes are nullsub_86 and nullsub_241 (486ae0, 486af0), so 486840 is probably DrawDebugSquare (s5c).
- Other leads: ana's questions on #2462 and #2892; aud82's style question on CastShadowEntityXY's transform pairs; pco's
  lead that Rect.h and Vector2D.h weren't precompiled in the original; CarFXRenderer's held GetDirtMaterial; vtb's next
  `.rdata` differences from 858b10; biu's Pad.cpp head block and Physical.h and PedIntelligence.h member orders.
