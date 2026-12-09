# link7's bytes in place are cumulative, so two wrong sizes can cancel and the object count is the honest measure

Family: tools

**Symptom:** a pull request fixes one object's data order, and `link7.py --compare`'s `.rdata` bytes in place drop
from 87% to 24%. Or a log says the base was already low. #4190 fixed Ped.obj's pick-any `__real@3f7f0000` and reported
`.rdata` bytes in place going from 0x1114f to 0x1112f. Both numbers were wrong as a comparison (aud81). Main
(e62cbfbcd) had 0x3efe6 of 0x47f47 in place (87.55%), and #4190 gave 0x1112f (23.73%). inc's base log
(`logs/link7-base.log`) had been written by an earlier trial and wasn't main's.

**Try:** read bytes in place as cumulative, and count objects.

- One input of the wrong size shifts every byte after it, so bytes in place measure the first wrong offset as much as
  any one object. Two wrong sizes can cancel. On main, Ped.obj's pick-any `__real@3f7f0000` put the objects after it
  off by +8, and PedIntelligence.obj's pick-any `??_7CEntityScanner@@6B@`, at 86c96c in place of the original's 86cd40,
  put them off by -8. Everything from PedType.obj on was in place only because the two cancelled. Fixing Ped.obj alone
  shifted PedType.obj and everything after it by -8. From rpworld's d3dx9shader.obj (8755d8, 16-aligned) the shift was
  -0x10, and LINK's `.rdata` went from 0x4b2a0 to 0x4b290.
- The number of objects laid out as the original's is translation-invariant, and that's the right measure. #4190 took
  it from 306 to 307 of 333, a real improvement. vtb then placed the vtable (#4194), and bytes in place went to 87.86%
  ([the vtable rule](2026-11-26-1438-cl-13-writes-a-vtable-next-to-the-first-function-that-stores-it-so-an-in-class-constructor-can-misplace-a-whole-rdata-run.md)).
- Measure the base on the exact main you merge with, in a fresh build, never from a log an earlier trial left behind.
- `.text` works the same way. #4197's right move cost 10 bytes in place in CarFXRenderer, because a 10-byte setter had
  sat at its own address only by coincidence (aud85,
  [the .pch order](2026-11-26-1438-the-originals-precompiled-inline-copies-fit-one-pch-order-but-ours-cant-take-all-of-it-because-our-units-il-is-shorter.md)).
  An earlier case with `.data` is [11-25-0016](2026-11-25-0016-score-a-units-function-local-statics-against-config-datas-original-addresses-as-mains-own-can-be-out-of-order-and-link7s-data-bytes-in-place-can-fall-while-the-order-improves.md).

Kit: `fm/aud81/kit` (span.py, around.py, closure.py, where.py, base.sh).

**Update (aud96, 2026-11-27):** being translation-invariant, the laid-out count can't see an input the original
lacks. #4221's empty-inline DebugLine3D put a 16-byte copy ahead of CPathFind::Init, and LINK's code section stayed at
716 of 883 objects laid out as the original's while its objects at the original's address went from 716 to 431 and
`.text` bytes in place from 89.82% to 19.75%. Read all three
([11-27-0612](2026-11-27-0612-a-called-empty-inline-is-never-byte-neutral-in-cl-13-as-it-leaves-a-copy-the-original-may-lack-so-gate-inline-changes-on-link7s-text-bytes-and-objects-at-address.md)).
