# cl folds a mask under a narrower consumer only within one expression, so a named value with two consumers keeps it

Family: locals

**Symptom:** the original adds a byte to a masked index with no `and` (`movzx eax, [seed]; movzx ecx, [OldLink]; lea
edx, [eax+ecx]` then `and edx, 7`), and naming the sum to share it brings the mask back (`xor eax, eax; mov ax, [addr];
and eax, 3FFh; add eax, edx`). CCarCtrl::UpdateCarOnRails (436540, #2730): the wobble's
`RandomSeed + OldLink.GetIndex()` under `& 7` for `.x` and `>> 3 & 7` for `.y`, the same for NewLink.

**Try:** keep each sum inside the expression that narrows it. lds (#4139, 2026-11-25) found that cl drops
GetIndex()'s `& 0x3ff` only inside one tree, where a narrower consumer (`& 7`, `>> 3 & 7`) sits over the `+`. A named
local is one value with two consumers, so cl computes `seed + (addr & 0x3ff)` once and keeps the mask, whatever its
type. And the original doesn't share the sum: it computes it per statement (`lea` for `.x`, `add` for `.y`), sharing
only the loads. Eleven namings measured, from the wobble's first instruction (+22f):

| Naming | Bytes | Length |
|---|---|---|
| `Int32` both, together / each before its uses | 680 / 654 | 0x554 / 0x553 |
| `const Int32`, together / separate | 680 / 654 | 0x554 / 0x553 |
| `UInt16` | 680 | 0x55c |
| `UInt32`, `const UInt32` | 686 | 0x57c |
| `UInt8` (byte adds, `add al, dl`), separate | 637 / 635 | |
| an `(Int32)` cast in the initialiser | 680 | 0x554 |
| `& 63` in the initialiser | 642 | |
| CLinkAddress locals for OldLink/NewLink, whole tail / wobble only | 1024 (frame 0x7c) / 677 | 0x4c5 |

So no shared seed can match, and c2b's #2730 lead (naming the two wobble seeds to save two pools,
[11-25-1407](2026-11-25-1407-a-late-temporarys-number-is-32-times-the-pools-opened-before-the-late-pass-plus-the-late-temporaries-before-it-so-a-dead-block-in-a-big-function-moves-only-pools.md))
is closed: the two pools have to come from somewhere other than the wobble sum. The function needs two pools fewer
(-64) or about +960; a merged repeated expression only adds whole pools, and 30 of them would be a pad.

**Issues:** #2730 stays blocked (the lead is closed).
