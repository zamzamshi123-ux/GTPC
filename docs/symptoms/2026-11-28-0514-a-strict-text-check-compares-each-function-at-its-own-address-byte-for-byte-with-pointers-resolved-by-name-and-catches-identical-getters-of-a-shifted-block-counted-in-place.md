# A strict `.text` check compares each function at its own address byte for byte, with pointers resolved by name, and catches identical getters of a shifted block counted in place

Family: tools

**Symptom:** `link7.py --compare`'s `.text` bytes in place rise by more than the functions that moved explain. #4301
(evh) took it from 0x3f7d48 to 0x3f818b (+0x443). aud121 split that per input with aud120's `tsec.py`, and the sums
equal link7's two figures exactly (#3750
[7232522413](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7232522413)):

- **+0x427** is EventHandler.obj inputs at their own address, 104 → 152 inputs.
- **+0x1c** is 7 inputs counted in place while our copy of the function is elsewhere: 4b7f90, 4b7fd0, 4b8010, 4b81a0,
  4b81b0, 4b8460 and 4b84a0. They are 4-byte getters such as `8b 41 14 c3` (`mov eax, [ecx+14h]; ret`), and
  Events.h's block, shifted +0x60, put another getter with the same bytes at each of those addresses. For example,
  our CEventVehicleCollision::GetVehicle (the original's 4b7f30) landed on 4b7f90, where the original has
  CEventPedCollisionWithPed::GetOtherPed.

That isn't the pointer tolerance of doc67's
[`mov eax, imm; ret` file](2026-11-28-0151-link7s-text-in-place-can-count-a-mov-eax-imm-ret-with-another-immediate-as-equal-as-both-immediates-read-as-branches-into-the-image.md).
These bytes are exactly equal. The measure compares bytes at an address, not which function is there. No count
`evh` reported was wrong, but `.text` in place alone would have overstated the gain.

**Try:** report a count from the map next to link7's bytes, and check those functions strictly.

aud121's `strict.py` (zsrv's scratch `fm/aud121/kit/strict.py REALMAP EMUMAP OBJ`, run from a worktree with
devenv.env) works like this:

- A function of OBJ is **at its address** only when its own name has the same address in the real map as in the
  `--emulate-order` map, which has the original's addresses.
- For those, it compares the linked image's bytes with the exe's over the function's size (from config/functions.csv)
  with **no tolerance**.
- Where they differ, it disassembles both with capstone. A difference passes as **pointer-only** when the mnemonics
  and lengths agree and every differing operand is an address in the image on both sides that our map names as a
  symbol the emulated map has at the original's value, that is, the same symbol. Anything else is **suspect**, and a
  pointer with no name is **unverified**.

What it measured this round (0 suspect and 0 unverified in each):

| PR | object | at its address | byte-exact |
|-|-|-|-|
| #4301 (aud121) | EventHandler | 103 → 156 of 263 | 75 → 136 (the other 20 pointer-only) |
| #4303 (aud122) | carai | 42 → 49 of 67 | 39 → 46 (3 pointer-only) |
| #4306 (aud123) | Events | 605 → 606 of 655 | 590 → 591 |
| | EventHandler | 156 → 160 | 136 → 140 |
| | script8 | 68 → 90 of 90 | 66 → 88 |

Related checks:

- aud122's `offaddr.py` does the other side. For each function not at its address, it compares our bytes with the
  exe's at the original's address, names resolved: carai's were 25 of 25 equal before #4303 and 18 of 18 after.
- aud121's `rstrict.py` does the same for a `.rdata` range. In 85b88c-85bae8 only 12 dwords differ, all entries of
  CEventLeaderExitedCarAsDriver's vtable pointing to the same symbols.

**Read the image you think you're reading.** `strict.py` reads `build/link7/gta_sa_passes.exe` (link7.py's
`PASSED`), and every link overwrites it, the emulated one too. The evh kit's `l7.sh` runs `link7.py --compare` and
then `--emulate-order --compare`. So strict.py run straight after it reads the emulated image, where every function
is at its address: aud123 got Events 606 of 606 and script8 90 of 90 that way. Run `link7.py --compare` again
right before strict.py (aud123's `fm/aud123/kit/strict.sh` does), or copy the real image aside before the emulated
link. The same holds for any tool that reads that file after a `--emulate-order` run.

The emulated image doesn't always show itself in the counts. cen7's first strict pass on 0427f2780 read it by
mistake. It gave the same at-address and byte-exact counts as the real image, but flagged 7,198 pointers as
unverified, against 0 on the real one. So a large unverified count is the sign. cen7 discarded that pass, and its
`fm/cen7/kit/strict.sh` runs build.py and a plain `link7.py --compare` before strict.py. build.py comes first because
`build.py --link-only --link7` leaves LINK's image in `build/gta_sa_original.exe`, and link7.py then refuses to run
([11-20-1525](2026-11-20-1525-after-a-failed-build-copy-the-compact-exe-over-build-gta-sa-original-exe-before-trusting-try-func.md)).

So:

- Give "functions at the original's address" (and byte-exact, for an audit) from the maps alongside `.text` in
  place.
- When the two disagree, a per-input split (`tsec.py`) and strict.py together show which bytes are real.
- link7's measure is tools/, which is the maintainer's. A stricter in-place rule, one that also checks the function's
  name, would be their change.
