# cl 13's group-path region kills follow a register that every block of the region leaves unused

Family: locals

**Symptom:** a temporary (here &pObject's `this + 4`, CPickup::Update 457410) is dropped in the first colour pass along
with many other ranges. Its first split piece then runs a long way, down a branch path to a later read, where the
original reloads it. No kill tuple in the split log falls on that path.

**What cl 13 does:** when 3 or more ranges are dropped at once in a function with 100 or more blocks,
colour_insert_region_kills (1074ea54) takes the group path. The per-range walk of #3034 and #3038 is not used. Phase 1
visits the blocks in block-number order. For each block it takes the dropped set's candidate registers minus the
registers already busy in that block. If none are left, that block gets per-range kills (sub_1078938D) and group 0.
Otherwise it joins the group of the first predecessor (then the first successor) whose union of busy registers doesn't
cover all of those candidates, and adds its own busy registers to that union. If no neighbour's group fits, it starts
a new group. Phase 2 walks the blocks in reverse. If only some of a block's predecessors are in its group, each
predecessor that isn't gets a kill at its end. If none are, the block gets a kill at its start. Successors work the
same way: a kill at the start of each successor outside the group, or at the block's own end if none are inside. A
group-0 block gets kills at both its start and its end. Kills next to an existing kill tuple merge into it. Return
sites: 1074eeba (an outside successor's start), 1074eedd (the block's start), 1074ef13 (an outside predecessor's end),
1074ef67 (the block's end), 1074efdc/1074f009 (group 0). So a group is a stretch where one register stays free
throughout, and kills land only where that stretch ends. In 457410's pass 1 the only range to take ebx is a temp in the
plain arm's x87 distance blocks, because of the byte-value charge on ebx. Group 1 therefore spans the first part, the
bribe arm, the camera and save-game tests and the plain arm up to that point, and tv2048's first piece is never cut on
the way.

**Try:** log the groups (helpers/pk2/grphook.py: `gc B<blk> cand=` per block in phase 1, `gg B<blk> g=` in phase 2;
grp.py replays the unions). To end a dropped range's piece at block B in a group-path pass, a range coloured in that
pass must make every candidate register busy at B, or make B's free candidates fall inside the group's union. A no-code
statement change won't do it unless it changes which register some range takes in that pass. Pair it with the per-block
priority hook (idareg's `hk.py block`, helpers/pk2/contrib.py) to see what a piece's cut does to the next pass's race.

**Predecessor order (hd4, 2026-11-17):** phase 1 tries a block's predecessors in the order of its edge list (`[block+8]`,
which is not block order), and the block joins the FIRST one whose group's union still leaves one of its free candidates.
Only then does it try successors. So which group a join block takes depends on which incoming edge is first in the list.
A different first edge can also be the trigger for a group change, not only a register busy at the block. In 457410's pass 1 the bDoPreRender join
(B143) lists the plain arm's z-test failure edge first (B116, group 1) and the xy-test failure edge second (B141, group 5,
the x87 blocks where ebx is busy). Writing that distance test as `if (dz) if (dxy)` instead of `if (dz && dxy)` puts
B141 first. The join then takes group 5 and so does the whole weapon part, kills go on the ends of the group-1
predecessors, and the code up to 457969 matches. Checked with a hook (scratchpad hd4/grphook.py, which logs each phase-1 block's
predecessors and their groups as `<-B<n>:g<k>`): when a group change is expected but doesn't come, read the first
predecessor before looking for a range that would make a register busy.
