# 2026-11-17: CPickup::Update, what the second colour pass needs (hd6)

**Done:** CPickup::Update (457410) is unchanged in code, still 208/136 and still a draft. I read the colourer's log past
the first group path, with hd4's hooked compiler (scratchpad `hd4/BIN2`) and two new scripts in `hd6/`:
- `p2.py <out dir>` lists the picks and drops after each group path;
- `batch.py <probes.py>` applies a list of text replacements one probe at a time and prints, for each, the counts, whether
  370 is compared with `bx`, the refusal head's group and first predecessor, and the first picks after the first drop.

I ran about 30 probes. The notes on the draft list them.

**Learned:**
- After the first drop the colourer runs on down one list. It doesn't start again, so the "passes" are only the places
  where a pick hands back ranges. After the first drop the picks are: `this`'s first-part piece (168) takes ebx. Its
  group-5 piece (117, free ebx ebp) takes ebp. pPlayerPed's group-5 piece (105, only ebx left) takes ebx. That last pick
  drops the constants 370 (range 13, prio -113), 6 (range 14), 2, TheText, 21 and one more. A piece of 6 later takes
  ebx in the Type chain (`mov ebx, 6`).
- A correction to hd4's notes: 370 is range 13, in constant bucket 50. Range 21 is the constant 4. 370 isn't in the first
  drop, because pass 1 ends at $T52891's ebx pick (prio -2), before it gets to 370.
- 370 has the lowest priority there, so it gets ebx only if no piece overlapping it (from the 370 test to the jetpack
  test) holds ebx when its turn comes. In the original nothing else does. `this` is in memory at the 370 test (tv2048 is
  rebuilt in edi), in esi over the Type chain and the Frenzy arm, reloaded in the refusal chain, and in ebx only from the
  shake test on. pPlayerPed is reloaded in the weapon block and the refusal chain, and is in ebp from the switch's first
  case on. So the original cuts both ranges at the shake test's `if (bPickedUp)` (B216), and cuts `this` again at the
  Type chain's start (B149). Our group 5 runs through both places.
- In the group path, B216 would leave its predecessors' group only if that group's union covered all of its free
  candidates (ecx edx ebx ebp esi). Group 5's union leaves out only ebp. The only pass-1 ranges in ebp are the mine
  loops' and tv2437 (&m_WeaponSlots[Slot], in group 6). The refusal head (B196) always takes the group of its first
  predecessor. That is the edge block where the Type chain's failures meet, in group 5. It is never the weapon block's
  end, B192, in group 6.
- None of the weapon-part and refusal-chain forms I tried changes those three picks. Two forms change pass 1 instead and
  are worse: the bDoPreRender test under `bPickedUp &&` or as an assignment. So did Android's save-game form, with the
  plain arm in an `else` (328/207 with one `&&`, 269/194 nested).
- libGTASA's rows, checked again: the plain arm has 1282:10, :28 and :43, then 1284:11 three times, then a branch into
  the bribe arm's shared code. Nothing there backs the nested distance test, and nothing there gives another way to order
  the join's predecessors.

**Decided:** I kept the draft as it was and added a dated note.

**Next:** the requirement is a group boundary at B216 and one at B149 in the first group path, or something that keeps
pPlayerPed's group-5 piece out of ebx. That means a pass-1 range busy in ebp over the refusal chain, or a refusal head
whose first predecessor comes from group 6. A hook that prints each piece's blocks (the live range's block set as it
is split) would show whether the original's pieces come from the first group path or a later one.
