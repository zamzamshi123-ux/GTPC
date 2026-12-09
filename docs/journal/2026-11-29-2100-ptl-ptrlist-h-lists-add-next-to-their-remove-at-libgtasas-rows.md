# 2026-11-29: #3751 (ptl) PtrList.h's lists' Add next to their Remove, at libGTASA's rows

**Asked (maintainer):** wgv (#4388) found Entity.obj's four list copies come out in PtrList.h's body order, Add S,
Add D, Remove S, Remove D, where the original has each list's Add next to its Remove: Add S 5335e0, Remove S 533610,
Add D 533670, Remove D 5336b0. Put PtrList.h's bodies in libGTASA's order and measure every reader.

**Answer:** landed. Both lists' `Add(void *)` move out of their classes, each defined right ahead of its `Remove`.
Copies 175 → 174 (Entity's `CPtrListSingleLink::Remove` 533610 is in place), own 0. No other reader moves.

## The evidence: the bodies' rows

wgv's lead was the declarations (`defsites.py`, both ABIs: PtrList.h:97/98 and 115/116). The definitions' place is in
the line table of the functions that inline them (`lines.py -c`, both ABIs):

| body | rows | inlined in |
|---|---|---|
| `CPtrListSingleLink::Add` | 126 | CQuadTreeNode::GetAll |
| `CPtrListSingleLink::Remove` | 141-151 | CQuadTreeNode::DeleteItem |
| `CPtrListDoubleLink::Add` | 175 | CPhysical::Add |
| `CPtrListDoubleLink::Remove` | 189-199 | CEntity::DetachFromRwObject |
| the nodes' Add and Remove | 220-293 | the same functions |

The classes end by line 117, so the lists' Add aren't in-class bodies. They're defined after both classes, in the
order Add S, Remove S, Add D, Remove D, and then the nodes' functions. That's the new layout of PtrList.h. The old
comment's lines (134, 183, 218-279) were these rows read before the Adds were placed.

## Measured (main c075065af)

- build `matches`, and so does the ld relink.
- seq2: copies 175 → 174, own 0 → 0. The only change is Entity's 533610 fixed; nothing new is out of order.
- `link7.py --compare`: own functions out of place 0 of 473. `.text` bytes in place 0x425759 → 0x4257e0.
- LINK 7 image: **28,609 → 28,459** bytes differ against the compact exe, **27,063 → 26,913** against the patched one.
- bssdump: 0 of 473 objects differ.

## The count: +4 after PtrList.h, backed, every window still holds

The two out-of-class definitions cost 2 symbols each (the definition's own `this` and `pPtr`). `il-dump.py` on
PedGroup, Stats and Entity: every symbol after PtrList.h is 4 higher, nothing ahead of it moves. It's a backed payment
(the rows above). Every count-fragile function matches at 0, and `count-windows.py --shifts -2:2` against main:

| function | main | now |
|---|---|---|
| AEPoliceScanner 4e6f60 | -2..+0 | -2..+0 |
| ControllerConfig 52fe10 | -0..+2 | -0..+2 |
| carctrl 430050 | -2..+2 | -2..+2 |
| PedGroup 5f8180 | -0..+2 | -2..+1 |
| Stats 55a780 | -2..+2 | -2..+0 |
| every other | -2..+2 | -2..+2 |

PedGroup gains room downward and loses one upward; Stats now has no room upward.

After merging main 885bdceef (#4387, #4388, #4389): 172 copies, own 0, LINK 7 image 23,108 (patched 21,685), bssdump 0
of 473, the same windows as above, and every gate passes.
