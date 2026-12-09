# 2026-11-13: the frame log's refused slots and second packing (lgslot)

**Done:** on top of sp1's frame log (#2154) and fr1's `tools/frame-model.py` (#2171), what #2170 had beyond them,
in their line names:

- Each `frame var` line ends with `refused:` and the slots that turned the variable down, in the order tried, as
  `size:<n>` (too small) or `live:<n>` (something in it live with the variable). The lines are now printed as each
  variable is packed (arguments first, then the list's order; `id` is still the place in the list), with the live set
  the packing goes by, which for a variable C2 marks (`+6` bit 4) is made "live with every other" first (`107dab86`,
  `10776f6d` for arguments).
- `frame args offered=<n> taken=<n> bytes=<n> ebp=<0|1>` after the first packing, and `frame again` when `107774cc`
  packs every local again without the arguments' slots (some took one, the new slots came to 112 bytes or more, the
  locals aren't reached through `ebp`), followed by the second packing's `frame var` lines.
- `tools/frame-model.py` models the second packing, takes `offered` from the log, and gives the arguments' slots
  their arguments' live sets (they had none). That gives the logged frame for all 683 functions with one in 17 files
  (fr1's journal had 204 of 234 in seven, with the argument-slot rule unknown). Without the second packing 633 come out
  right, and without the arguments' live sets 649.

Objects with the hooks are the stock compiler's for all 17 units (lgblk's `coffcmp.py`): train, pathfind, Ped,
VehicleModelInfo, Weapon, WaterLevel, PointLights, Bike, Automobile, Camera, World, PedGroup, EventHandler, Stats,
Sprite, StencilShadows, AEVehicleAudioEntity.

**Learned**
- What fr1's argument-slot rule was missing: the second packing (50 of the 683 functions) and the arguments' own live
  sets, many arguments being live with everything (34 more). A function with a 16-byte aligned local offers no
  argument slots at all (arguments through `ebp`, locals through `esp`).
- `ebp=1` showed up only in a scratch function calling `_alloca`; none of the 683 game functions has it.

**Decided**
- The refused slots go on the `var` line, as the maintainer asked, rather than a line per pair: the list is short
  (only slots tried before the one taken), and it says at a glance which variables a size or a lifetime kept apart.

**Next**
- What sets the `+6` bit 4 C2 marks variables with (it's on many arguments and a few locals).
