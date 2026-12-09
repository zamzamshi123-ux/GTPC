# When the image census runs out of unclaimed work, split it by what would move each byte, and treat "proved blocked" as blocked only under today's rules

Family: tools

**Symptom:** the census by LINK 7 image bytes
([the anchor file](2026-11-29-0217-link-7-image-bytes-follow-the-copy-each-objects-shift-starts-from-not-the-count-of-copies-so-rank-by-anchor-and-charge-refused-functions-to-the-callee.md))
has almost nothing unclaimed left, and the remaining bytes all sit in objects that someone has already tried.

**Try:** split what's left by what would move it, not by cause. cen11 (#3750
[7250094814](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7250094814); zsrv's scratch
`fm/cen11`, imgattr.py and sim1.py) and sum13's addendum on #3296
([7250192353](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7250192353)) split 57c29bc18's
63,687 bytes three ways:

- about **1 KB** of open agent work (cen11's leads a-c, which lst then took: #4365, -393);
- up to about **9 KB** that waits on rulings (only about 1.8 KB of it measured);
- about **37 KB proved blocked**: no backed lever under today's rules, so it needs new compiler evidence, not a ruling.

**But "proved blocked" didn't hold.** Within two hours the maintainer's fleet took about 15 KB out of it, by new
rules rather than rulings: rpl found replay's cause, the first user of the implicit `CPlayerInfo::operator=`, and
placed it by definition order, untagged (#4359, replay 10,252 → 249). fea found Frontend's gap in Frontend.h's own
order and landed it with two FAKEMATCH include lines (#4366, Frontend 5,476 → 261). spr's Sprite (5,311) was in the
"M" bucket and went with a ruling (#4362). So list blocked objects with the model they were measured under, and
re-read them after each new rule.

**On main cbb43827c** (doc74, imgattr over `build.py --link-only --link7`; scratch `fm/doc74/img`): **42,158** bytes
differ (40,612 patched): `.text` 40,803, `.rdata` 1,289, `.data` 66.

| what would move it | bytes | objects |
|-|-|-|
| a ruling on a measured invented form | 10,681 | pathfind 5,229 (stw's s3), TaskAnims 3,425 (own4's A), StencilShadows 1,487 (S), Timer 540 (T) |
| no form at all, even invented | 10,757 | Bmx 2,827, cover 2,013, carctrl 1,261, handy 938, script12 926, Game 843, watercannon 762, AEWMADecoder 669, TaskGoTo 518 |
| open rulings with a ceiling | 7,768 | script 1,742 and AnimManager 509 (stub names), streaming 1,362 (stub rows), Events 981 (weather.h last), QuadTree 840 and Entity 424 (Rect.h), 2dEffect 726 and AEAmbienceTrackManager 488 (hold-steering), PedGroup 696 (aud124) |
| landed units' remainders | 3,126 | IplStore 1,547, Radar 758, Frontend 261, replay 249, Collision 180, script11 129 |
| the rest | 9,826 | 146 objects, the biggest Camera 1,282, script10 749, EventHandler 642, gangwars 626 (refused) |

- The four invented forms together are worth about 10.7 KB of ceiling; own4 measured A + S + T at -5,774 on d958d637b
  and stw measured s3 at -5,157 on 87449dc22.
- The proved-blocked bytes with no form at all are now about 10.8 KB, down from about 37 KB.
- IplStore's 1,547 is larger than cen11's 464. #4363 put it on the maths `.pch`, where CPlaceable::GetPosition
  goes out of place (cpo6), and imgattr's anchor is now CSimpleTransform::GetTranslate (ours 404330, the
  original's 404380). The whole image still fell by 430 bytes with that PR. Not
  re-measured by unit here.
