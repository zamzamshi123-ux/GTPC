# Callee-saved saves follow each register's region, and an early `||` return can pull them to the entry

Folded into docs/decompiling.md#callee-saved-saves on 2026-11-15.

Family: locals

**Symptom:** the body is the original's, register for register, but a callee-saved register is pushed in another
place: at the entry in ours, after some early returns in the original (or the other way round), so every return's pops
and the stack offsets in between differ. `CAEPedSpeechAudioEntity::AddSayEvent` (4e6550) pushed ebx and ebp at the
entry where the original pushes them with edi after the first three returns.

**Try:** work it out with the rule below (read in C2.DLL, `sw_place_saves` 1077a3fe, run by the prologue builder
1075e866 after register allocation; hooks in `ida/saveplace/kit/hk.py` log each round). In practice: an early return
written as one `if (a || b) return` has a block that the reverse postorder lays out last, right before the exit, falling
into it. If that return comes before a register's first use, the register's restore is pulled into the exit and its
save up to the entry. Two separate `if`s keep that block in line and the save late. AddSayEvent matched with
`if (!ResolveProbability(Probability)) return -1; if (AudioEvent != AUDIO_EVENT_SPEECH_PED) return -1;` for Android's
`||`.

The rule (cl 13 at /O2, game code):
- It only applies when 1075ea5c allows: optimising, no aligned frame, no C++ exception frame and none of a few other
  function flags. With a destructor object every save is at the entry.
- A block uses a register if any real instruction in it names the register (C2 1077a8c3). A register's region is the
  blocks that have a use on some path from the entry to them and a use on some path from them to the exit.
- The save goes where the region is entered: at the start of a region block that has no predecessor inside the region,
  or on each edge coming from outside. The restore goes where the region is left, in the same way.
- If there is more than one save point, the save goes to a block that dominates all of them (1077bdf0), and the region
  grows to match. In AddSayEvent that block was the entry.
- If there is more than one restore point, C2 takes the block j that post-dominates them all (usually the exit). The
  separate restores stay, gathered later in a new block in front of j, when j has other predecessors and the
  instruction laid out just before j's label is an unconditional jump or return, or when the block laid out just before
  j is itself one of the restore points. Otherwise the region grows into j, and j's predecessors from outside the
  region then become extra save points, which sends the save to the dominating block above (1077bb72).
- Regions that overlap only partly are made to nest (1077b456). If register A's save is outside B's region and A's
  restore is inside it, B's save moves to A's save point. So a register first used later is pushed with one used
  earlier when both regions end at the same exit. At one point the pushes go in the order ebx, ebp, esi, edi.

Checked on tiny cases (`ida/saveplace/kit/t1.cpp`, `t4.cpp`):
- Registers first used after an early return are pushed after it, and a register used before the test is pushed at
  the entry.
- Two returns in a row, with edi first used after the first and esi after the second, give two separate push points:
  the regions don't overlap partly, so they don't nest.
- Registers used in only one arm of an if are pushed and popped inside that arm.
- The same function with a destructor object pushes everything at the entry.
- `if (!g(n) || p->a != 52) return -1;` sends edi, first used after it, to the entry. ebx stays late because the
  `||` return's block is one of ebx's restore points. As two ifs, both registers are pushed after the first return.
