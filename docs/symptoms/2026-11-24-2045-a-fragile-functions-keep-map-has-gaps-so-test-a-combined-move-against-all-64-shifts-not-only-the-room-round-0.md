# A fragile function's keep map has gaps, so test a combined move against all 64 shifts, not only the room round 0

Family: tools

**Symptom:** the room table says a unit has no room on one side, so a set of moves that adds symbols ahead of its keys
looks blocked. On #4095's tree, ControllerConfig 52fe10 was -12..+0, Stats 55a780 -0..+1 and carctrl 430050 -0..+5
([11-24-1647 (rooms)](2026-11-24-1647-after-4095-four-fragile-units-have-no-upward-room-and-camera-has-two-symbols-downward-so-a-change-to-a-shared-header-has-to-be-measured-on-every-unit.md)).
Each of #4061's remaining moves costs them +1 to +4, and the sum costs more than that.

**Try:** read the whole map, not the room. The room is only the run of keeps that contains shift 0. Past its edges
a map can keep again, in runs or single shifts. `cwprobe.py --full` prints every shift from 0 to 63 (`#` keeps, `.`
differs). These are cmk2's maps on #4095's tree (`~/.cache/gtasa-pc/fm/cmk2/base-full.txt`):

```text
4c2610 #.........######################################################  EventHandler -31..+0
52fe10 #....##....###...###################..#.#.#.#.#.#.#.############  ControllerConfig -12..+0
55a780 ##....##..###.####..#..##.###..######.##.#.##..###.#.#########..  Stats -0..+1
430050 ######..###.....##############################################..  carctrl -0..+5
```

cmk2 (#4098) priced every move with il-dump and searched the subset sums against these maps, not the rooms. The set
it landed puts each unit on a keep outside its room:

- EventHandler +10 (3 + 2 + 1 + 1 + 1 + 1 + 1), the first keep of its upper run;
- ControllerConfig's literals +6 (TheText +3), the second of its +5/+6 pair;
- Stats +14, with FileLoader.h's GetNameAndDamage (+4) in the set;
- carctrl's `boats` key +10, the top of its +8..+10 run (TheCamera doesn't move).

None of them needed a payment. A sum the room table would have refused landed six more #4061 sites. When the keys
move by the same amount, the new map is the old one turned round. Before and after on aud51's cwprobe of the merged
tree (`~/.cache/gtasa-pc/fm/aud51/cwprobe-main.txt`):

```text
4c2610 #######################################################.........  EventHandler -0..+32 (keeps to +54)
52fe10 #....###...###################..#.#.#.#.#.#.#.#..##########....#  ControllerConfig -1..+0, then +5..+7
55a780 ####..#..##.###..######.##.#.##..###.#.#########..##....##..###.  Stats -0..+3
430050 #.............##############################################..##  carctrl -2..+0, then +14..+61
```

EventHandler's and ControllerConfig's are the old maps turned by 10 and by 6. Stats' is turned by 14. carctrl's is not
a turn of its old one: its keys moved apart (TheCamera 0, `boats` +10), so its map was measured again. So after any
combined move, take the new maps from cwprobe, not from the old ones.

This extends the mod-64 subset sum
([11-24-1647 (mod 64)](2026-11-24-1647-a-count-window-is-mod-64-so-when-a-units-keys-move-together-price-the-moves-as-one-subset-sum-of-measured-deltas-that-wraps-them-back-in-from-below.md)):
check each candidate sum against every `#`. cmk2's kit is `~/.cache/gtasa-pc/fm/cmk2/k/`. `items2.py` holds the moves
as text edits. `meas2.py` takes the il-dump key deltas of each move alone, and `model2.py` gives each fragile
function's verdict from the full map. The measured table is on #4061 and in `~/.cache/gtasa-pc/fm/cmk2/model-table.md`.
