# The valued-locals threshold is C2's temporary numbers moving in steps of 32

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** `CCover::Update` (6997e0, #269) matches with 26 or more dead `int zzN = 0;` locals and not with 0 to 25
([2026-11-12-1540](2026-11-12-1540-valued-locals-sweeps-need-0-to-63-and-can-be-a-threshold.md)). The function's /FAs
listing shows why it's a threshold. Its C2 temporaries (`tv<n> = -32`) start at:

| probes | first tv | vehicle loop's Magnitude |
|---|---|---|
| 0 to 25 | tv819 | y, z, x (ours) |
| 26 to 57 | tv851 | x, y, z (original) |
| 58 to 89 | tv883 | x, y, z |
| 90, 122 | tv915, tv947 | x, y, z |

So each 32 symbols the function gains move C2's temporaries up by 32, and the draft sits 6 below one of those steps.
Only the 819 band is wrong. With the object loop removed, the temporaries start at tv670 and the order is x, y, z
for 0 to 64 probes. What decides it is where the temporaries fall, not a mod-64 residue of their first number (883 is
51 mod 64 like 819, and it's right). The maintainer's il2 found the register allocator's lines identical for 25 and 26
probes, with only the tv numbers different.

What moves it, measured on the whole function (threshold in probes at the top of the body):

- dead probes count anywhere: at the top 26, just inside the vehicle block 26, inside the last (`& 7`) block 25 to 28;
- 30 dead locals in the body of an inline called once: matches with no other probes;
- `N` extern declarations right before the function, 0 to 70: never (they don't move the function's own symbols);
- an empty inline with 5, 6 or 7 parameters, called once: tv819, still wrong;
- Android's `Int32 i;` at the top, and its single `if` in the vehicle loop: 26, unchanged;
- a local of a class with an out-of-line destructor (EH): 22, so it brings 4;
- `CPtrListDoubleLink::Add` inlined (only possible with that EH local): 22 with it and without it, so it brings 0.

**Inlining a callee with a `new`:** `m_ListOfProcessedBuildings.Add(pBuilding)` gets no `C2LOG:` line and stays a call
in a caller with no EH, even when Add is `__forceinline`. That's the rule
[2026-11-12-0229](../decompiling.md#calls-and-inlining-calls) found. With an EH local
in the caller it's scored (`cost78=54 early=46 weighted=36`, `go=1`). The original's Update has no EH and has the node
written out, so the written-out `new CPtrNodeDoubleLink(p)` plus the node's `Add` is the form that gives its bytes.

**Try:** for a threshold like this, read the listing's first `tv` number at the probe counts on either side. That gives
how many symbols the original has more than the draft (here 6, or else enough fewer to leave the band). Then look for
whole locals or inline bodies with locals, not for inline parameters or an inlined call with nothing dead in it.
