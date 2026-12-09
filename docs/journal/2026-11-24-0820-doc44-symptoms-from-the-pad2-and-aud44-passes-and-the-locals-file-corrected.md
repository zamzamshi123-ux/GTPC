# 2026-11-24: symptoms from the pad2 and aud44 passes, and doc43's locals file corrected (doc44)

**Done:** I wrote up our pad2 #4067 and aud44 #4070, and corrected doc43's locals file (#4068) with aud44's limit.
Almamu's own passes aren't documented here. Both PRs merged during the pass. The branch started from main 82632867a,
and origin/main 89b215f55 (#4067 and #4070 in) is merged in.

Every line of ours I cite was read on the merged tree. doc41's `repoint2.py` (in `~/.cache/gtasa-pc/fm/doc44/kit/`)
moved the cites of the 2026-11-23 and 2026-11-24 symptom files that pad2 and aud44 shifted, from 82632867a to
89b215f55. Older files' cites were left alone, as in earlier passes. libGTASA's locals for the five functions came from
doc38's `bvloc.py` over aud34's cached dump: none of pad2's new locals is in the DWARF, and the train and carctrl lists
in the new file are the DWARF's.

New files (both `2026-11-24-0813-`):

- [incremented pads and dead temporaries](../symptoms/2026-11-24-0813-an-incremented-local-pad-can-yield-to-one-used-bool-holding-a-compare-and-a-dead-temporary-or-dead-calls-to-a-few-used-locals.md)
  (locals): pad2's one compare-shaped bool for Heli's five increments, the UInt32 sum in place of carctrl's increment,
  two locals for Physical's dead temporary and four for Ropes' dead calls, and the sites where it fell short
  (FlyingControl's frame, CreateRoadsignAtomicA's 39).
- [a used-local payment can still be a pad](../symptoms/2026-11-24-0813-a-used-local-payment-is-still-a-pad-when-its-locals-are-there-only-to-be-counted-used-once-unknown-to-the-dwarf-and-noted-as-the-mechanism.md)
  (locals): aud44's honesty test, the two re-tagged functions and the borderline ones left untagged.

Extended:

- 11-24-0731 (pads count locals): the "falls short" paragraph now says what pad2 and fmb did with the sites it called
  untried, and a correction paragraph gives aud44's limit.
- 11-16-2352 (a new block renumbers statics): pad2's braced `fMinZ` ahead of Ropes' `RelHookWeightHook`.

**Learned:**

- pad2's `{ }` gotcha was already a known kind (11-16-2352). What's new is that braces round an arm that was already an
  `if`'s add a scope too.
- doc43's file said #2345's pad stays. fmb's #4056 had paid it with named `const` locals and the issue closed at 06:10Z.
- pad2's Heli runs tried 21 single candidates, and only the compare-shaped bool matched. The same bool without `!= 0`
  wasn't measured, so the file doesn't claim the compare is what does it.
- No new mac PR exists: `fm/mac-result.txt` is mac's 2026-11-20 pass (#3599), and aud44 found no pushed mac branch.

**Next:** whatever our passes land after #4070.
