# 2026-11-13: logging compiler: how the stack frame is packed (sp1)

**Done:** found where cl 13's `C2.DLL` gives locals their stack slots and logged it, in a section of its own (`.c2frm`,
after `.c2ord`; `build_frame`/`patch_frame` in `tools/patch-c2.py`). How it was found: the frame's size is worked out
at `1075a1c5` from a running offset at `1086c93c`, whose writers are `1071615e` (takes a size and an alignment, moves
the offset down) and a copy of the same arithmetic inside `10777084`. A scratch hook on `10715778`, the function that
gives one symbol an offset, showed it only runs as the IL is read, in declaration order, and that none of those
offsets are the listing's: `1075c096` forgets them, and `10777084` gives the real ones. From there:

- `1075c033` (from `1075a093`, the first pass after the register allocator): `1075c096` resets, `1075bdb7` walks every
  block's instructions and hands each operand's variable to `1075cca1`, `1075bc3f` numbers the list, `10776561` and
  `107778c7` work out which variables are live together, `10777084` packs and places.
- `1075cca1`: the list (`10895210`, linked through `+30h`/`+34h`) is kept sorted by size (`+20h`) ascending; a new
  variable goes after the last of its size; a variable met again has its count (`+38h`) raised and is moved back past
  those of its size with a lower count.
- `10777084`: a slot table (`108951fc`, 24 bytes a slot: the set of its variables, the set of those live with any of
  them, size, references, offset, alignment). Kind 5 (arguments) first, a slot each, keeping their offsets. The rest in
  list order: the argument slots in order (size at most the slot's, no conflict), then `107785cc`, which goes from the
  newest slot back to the first that isn't an argument's (skipping one less than half the variable's size), and makes a
  slot when none will do. It returns the bytes of new slots so far; over 128, `1079d2c0` sorts those slots by references
  * 1000 / size, descending: a quicksort that swaps the middle slot to the front as its pivot, so it isn't stable. Then
  the slots get their offsets from the last to the first, each below the one before.
- A Python model of the packing and the sort (kept in the scratch folder, not in the repository) gives the logged
  slots and their order exactly for `CPed::ProcessEntityCollision` (44 variables, 18 slots) and `CBike::ProcessControl`
  (177 variables, 30 slots), ties included.

The log: `frame refs` (the walk), `frame` and `frame var` (the list, with each variable's live set), `frame packed`
(the slots before a sort) and `frame slot` (each slot's offset and variables). Offsets are the listing's.

Checked: `deps/` isn't written to; VC6's patched DLL has the same hash as with `main`'s `patch-c2.py` (`cc35038b...`);
the objects of eight game files with their drafts (specialfx, Bike, Ped, train, Camera, carctrl, PedFight, Physical),
compiled with the logging copy and with the stock compiler into folders one letter apart, are the same size and differ
in three places: the timestamp, that letter and the compile time in the comment.

**Learned**
- The frame isn't laid out in declaration order at all. Size, then reference count, then where the last reference is
  decide the list, lifetimes decide who shares, and for a big frame the slots are sorted again by references per byte.
- References are counted before the last peepholes: `fstp x; fld x` is two, though the listing has one `fst x`.
- One variable with one or two more references can move three groups of slots: it joins another slot, and both slots'
  keys change, so the sort puts them elsewhere (docs/decompiling.md#the-stack-frame).

**Decided**
- No per-decision lines for the packing (which slots a variable was turned down by): the `live:` sets say it, and
  they'd be a line per pair in a big function.
- The model and the script that lines a draft's listing up with the original's offsets stay out of `tools/`: the change
  there is the patch and nothing else.

**Next**
- The same for VC6's C2 (RenderWare), which this doesn't log.
- The drafts whose slots are all that's left: read them with this (a pull request of its own).
