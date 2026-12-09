# C2's numbers can be replayed from one hooked log, so a count pad's window can be predicted before compiling a form

Family: tools

**Symptom:** a count pad (unused or incremented locals that only shift C2's symbol numbers) is tagged, and paying it
means finding readable code that shifts the numbers the same way. Each candidate costs a compile, and the issue's
history is a list of forms that missed by a few. Seen in #2101 (CTrain::DoTrainGenerationAndRemoval, train.cpp:807),
#2104 (CCarCtrl::PickNextNodeToFollowPath, carctrl.cpp:4435) and #2671 (CCustomRoadsignMgr::CreateRoadsignAtomicA,
CustomRoadsignMgr.cpp:301).

**Try:** replay the function's pool events instead (c2a, 2026-11-25, no PR; `~/.cache/gtasa-pc/fm/c2a/kit/c2sim.py`
with the pool hooks; `lg.sh` makes the hooked log). `load(log, funcre)` reads one hooked log's events, and
`replay(events, inserts=..., skip=...)` predicts every symbol's number with symbols added or removed: a number's first
appearance is a fresh pool slot and a repeat is the reuse of a freed symbol, so the free lists carry over. The model
behind it, consistent with c2b's
([11-25-1407](2026-11-25-1407-a-late-temporarys-number-is-32-times-the-pools-opened-before-the-late-pass-plus-the-late-temporaries-before-it-so-a-dead-block-in-a-big-function-moves-only-pools.md)):

- Each function starts at 0, with pools of 32 per class opened at the counter: locals (`c1`: locals, parameters,
  front-end `$T`s, split members, inlined callees' parameters), then `c2`, early temporaries (`c0`), `c3`; the late
  temporaries (`tvN`) come after. A number is 32 times the pools of any class opened before its own, plus its slot.
- The front end's walk numbers every named local and front-end temporary at its first IL reference, in source order.
  The inliner then takes each inlined call's by-value parameters; those that stay live (a by-value CLinkAddress, a
  CVector constructor's arguments used as members) leak, and each site's split `.x` members are numbered there. The
  `.y` members come in a second split pass after every `.x`.
- Ranks, all mod 65536 with the larger first: a symbol `32n`, a square `(mul a a)` `96n + 48`, a late temporary `64n`.
  So a square sum's order wraps at n = 683, and a temporary against a member flips where `2 * tv mod 2048 > member`.
- Locals added anywhere in the front end's walk, before the deciding site's inline expansion, give the same result:
  only the total counts, against where the early pools open.

Validated from the bare log alone: train's pad of k unused ints (k = 4, 12, 20, 24, 25, 32) predicted all 8 of its
Magnitude2D sites' numbers exactly (crK's measured table) and the window 20 to 24; roadsign's incremented float pads
predicted the window 39 to 46; carctrl's unused locals plus one increment, 11 to 17 (40 logged compiles agree). With it,
c2a proved the three blocked (numbers posted on each issue):

- **#2101**: the SF search loop's square sum needs its x member at 682 or less. It needs a net +20 to +24 or -8 to -18
  locals before the main arm's inline expansion; early temporaries don't matter. Each Magnitude2D site costs 9 to 11
  locals in the inliner, the only natural step that size. Every readable name measured is +1 or 0, and no readable form
  removes a local, as every one is a DWARF local or a by-value temporary the expression needs. The best honest total is
  +3 to +5. A payment is 20 one-symbol names, which aud44 ruled a pad.
- **#2104**: two levers, +1 early temporary (an increment or a `UInt32` sum, which changes the code's length by two
  instructions at every count) and +11 to +17 locals, which move the long-link test's FindLinkPointer members. Android's
  lane offsets and `OldDirY * OldLaneOffset` order are code-neutral but add nothing; the rest change code.
- **#2671**: the four RwV3dAdd commutes put the temporary first only if `2 * tv mod 2048 > m` against trans's members.
  Bare, `tv1094`/`1098` against 239/241. It needs the temporaries three pools later (72 to 76 early temporaries at the
  top, or 39 to 46 pairs at the pad), three pools earlier, or trans among the first 32 locals. Readable changes leave
  the temporaries at 1094/1095 and move trans by up to 4. `vtab` as an RwV3d would cut 30 locals, but libGTASA's DWARF
  and Android both have a CVector.
