# An expression written twice that C2 merges adds early temporaries and leaves no code, so it moves every late number by whole pools only

Family: locals

**Symptom:** a tag keeps a dead class-V block (`bool bDebug = false; if (bDebug) { ... }`) only for the late
temporaries' (`tvN`) numbers, and the docs list only brackets and named locals as live constructs that move them
([11-25-1407](2026-11-25-1407-a-late-temporarys-number-is-32-times-the-pools-opened-before-the-late-pass-plus-the-late-temporaries-before-it-so-a-dead-block-in-a-big-function-moves-only-pools.md)).
cfa's [11-25-1407](2026-11-25-1407-a-code-less-tests-spelling-class-decides-which-c2-passes-it-reaches-a-literal-a-known-variable-or-a-threaded-repeat.md)
says of #2740 that a bracket or a named float gives about 1 each.

**Try:** there is one more live lever, with hard limits. An expression the text writes again, which C2 merges as a
common subexpression, leaves no instruction but still adds its nodes as early temporaries. esc (#4136, 2026-11-25;
scratch `~/.cache/gtasa-pc/fm/esc/s3.cpp`, logging cl 13, `tvs.py`) found it, logging the `tv` numbers of the same two
statements S1 and S2:

| Variant | `tv`s of S1/S2 | Change |
|---|---|---|
| base | 128 129 142 | |
| a dead class-V block of 8 byte reads ahead | 233 234 247 | +105 |
| S1's 3-product sum written again after S1, merged, live | 160 161 167 174 | +32 |
| the sum in a named local, used twice | 128 129 142 | 0: a named local takes no `tv` |
| a 4-byte sum computed twice into two used locals | 210 213 214 227 | +82 (against +53 for the sum once) |
| an unused local summing 8 bytes (a pad) | 192 193 206 | +64 |

The repeat after S1 moved S1's own numbers, so the shift is global to the function, and the step is a whole pool (32),
as `tvN = 32 * P + L` predicts. esc first read this as the repeat taking late-temporary numbers, an exception to cfa's
"no readable code adds code-less value-numbered nodes" for #2740. mrl's measurements below narrow it: the repeat adds
early temporaries only, so it moves whole pools and never a residue, and cfa's #2740 proof stands. The readability of a
repeated expression still has to be judged per site. A repeat a person would write (the same
member chain read twice, a sum the text needs in two places) is plain; twenty repeats for a count are a pad by aud44's
rule.

**How it acts** (mrl, 2026-11-25, no PR; scratch specs and `tvl.py` in `~/.cache/gtasa-pc/fm/mrl/kit/`, validated on
four game functions): only through the early-temporary (`c0`) pool count.

- Each repeat adds its IL nodes as early temporaries whether C2 merges it or not; merging only decides whether it
  leaves code. Measured per repeat: a member load +1, a member product +4, a 2-product sum +10, a 3-product sum +15,
  `(S) * (S)` in one statement +33, a struct-array member re-read +6, `fRsHeight / float(nNumLines)` +3. No locals.
- Every late `tv` then moves by `32 * (ceil((c0 + d) / 32) - ceil(c0 / 32))`, with `c0` the function's early
  temporaries and `d` the repeats' nodes: whole pools only, and nothing while `d` fits in the last pool's slack.
- The place doesn't matter for the numbers: the same statement, the next one or another switch arm give the same
  shift. It matters for code: the repeat merges only with an earlier identical computation that dominates it, with no
  call or aliasing store between (a call between leaves code and the same numbers).
- A repeated statement that stores adds 1 late temporary after it; a merged subexpression adds none. In an unrolled
  loop the repeat's early temporaries are multiplied by the copies, but it adds no late temporary per copy, unlike a
  bracket pair, whose paren node survives into the late pass.

So it can give `k * 32` on every late number at once, but never a residue mod 32, and never two different shifts in one
function. Measured on the open tags:

- **#2740** (UpdateVirtualChannels): from `if (0)`'s `tv621` the slot needs `+401`/`402`, 12 pools and 17 or 18 late
  temporaries. Three merged re-reads of NumSounds (+24) give `tv653` (+32) with `if (0)`'s code; no repeat gives the
  residue. Blocked by arithmetic.
- **#2671** (CreateRoadsignAtomicA): needs 3 pools, which the lever can give, but the natural repeats (every trans.y
  with LineHeight's expression written out, +30, merged) give one, and none is backed: LineHeight is a DWARF local that
  Android uses in every arm. Blocked by readability.
- **#2735** (CastShadowEntityXY): needs two different shifts (the early `tv` +9 to +132, the bunch loop's temporary
  +240 or more). Its brackets do it because each paren node survives into the unrolled loop. The plane-z statement
  written twice: +241 early, 8 pools, no late temporaries in the loop. Blocked.
- **#2751** (CreateRoadBlockBetween2Points): a locals-numbering tag (split members' first references), which early
  temporaries don't move. Not applicable.
- **#2730** (UpdateCarOnRails) needs two pools fewer, or about +960 (30 pools), and a repeat only adds pools. Its
  natural repeats (the wobble sums, the ten FindLinkPointer expansions, which are never merged) are already in the
  text (lds, #4139). Blocked.
- **#2781** (PlayBackThisFrameInterpolation): the repeat can stand in for the probe's two pools of class-V terms but
  not for its dead GetSlot
  ([11-25-1543](2026-11-25-1543-replays-case-5-probe-is-two-probes-a-dead-getslot-numbered-in-any-class-and-two-pools-of-class-v-terms.md)).

When comparing a function with a switch, compare whole COMDAT sections (mrl's `fsec.sh`): `llvm-objdump
--disassemble-symbols`, which cfa's `norm.sh` uses, stops at the jump table (CreateRoadsignAtomicA: 200 of 539 lines).

**Issues:** none resolved; #2740, #2735, #2730 and #2781 proved blocked with this lever measured, #2671 blocked by
readability, #2751 not a late-temporary tag.
