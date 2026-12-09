# 2026-11-13: logging compiler: the block layout (lgblk)

**Done:** reversed the block layout of cl 13's `C2.DLL` far enough to log its decisions, in a section of its own
(`.c2blk`, after lgx87's `.c2x87`; the hooks are `build_blocks`/`patch_blocks` in `tools/patch-c2.py`, apart from the
cave's and the x87 ones). Where things are (`107bb222` drives a function):

- The optimiser (`107686ba`, `107355ee`, `1072d87e`) threads jumps through tests whose outcome is known (`107088de`,
  called from `107043ad`), making new labels and blocks where a flag was set.
- `10756ee4` runs `1075632d(1)`: `10755fcc` up to 17 times over the instructions ("tuples": `[0]` next, `[10h]`
  previous, byte `[8]` kind, 1Bh label, 12h jump, word `[14h]` line, which `10763457` turns into the file's line; a label's
  `[1Ch]` symbol has its listing number at `[28h]`). Cross-jumping: `107522a1` pairs the jumps of a label's list and
  calls `10779cff` (match backwards with `107521ba`, swap and size rules, `1077a1a8` joins the labels inside the two
  copies); `10752342` -> `107885f4`; `1075353a` and `10752869` -> `107761fd` match through dependence DAGs
  (`10750f38`). Each deletes a copy with `10753d80`. Jump rules: `10716506` (jcc over jmp), `1075679e` (flags),
  `10752758` (threading), `10753a67`.
- Every jump given a label goes through `10707aa3` (eax = label, prepended to the label's list at `[20h]` of the
  label tuple); `1070c1d2` moves all of a label's jumps to another.
- `10761e35` is the layout: its first loop pulls a later, unfallen-into target block after its jump (`1076259c` finds
  the block, `10762672` moves the range, `1077f51e` inverts `jcc L1; jmp L2`); its second moves a block after the jump
  (`10712980`) or copies a short block that ends the function in place of the jump (cost `1075f35f`, limit 20 at /O2).

Logged: `blocks order`, `merge`, `retarget`, `invert`, `pull`, `move`, `copy`. Validated on 583b40, 4e1180, 63a690 and
650bb0 (matching forms against the earlier, unmatched ones) and 5d8980 (a draft): see the symptom of the same time.
Twelve units' objects with every hook on were the stock compiler's but for timestamps and paths (`coffcmp.py`, below).

**Helpers:** `/home/owner/.cache/gtasa-pc/helpers/lgblk/`: `lc.sh <src> <tag> [flags]` (a logging compile into
build/blk), `same.sh <srcs>` and `coffcmp.py` (the stock comparison against build/src's objects).

**Next:** what `1075269c`, `10753a67` and `1071b56a` do; the size rule in `10779cff` (when two copies short of 20 bytes
are merged anyway); the `known` threading's choice of where the new block goes, which decides 63a690's kind of order.
