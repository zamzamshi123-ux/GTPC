# A redundant store Android has in every arm is only in some of the original's

Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.

Family: order

**Symptom:** several arms of an if/else tree each end by setting the same two locals to a constant, `MinVal1 = 1.0f;
MaxVal1 = 1.0f;`, one of them already holding it from its initialiser (`MaxVal1 = 1.0f;` before the tree). Android's
text has both stores in all eight arms. In the original four of the arms have no store of the second local: where it
lives on the x87 stack there's no `fstp st(0); fld 1.0f` (the value under the popped temporaries is left alone), and
where it lives in memory there's no `mov [esp + 14h], 3F800000h`; the other four arms have it. Ours stores it in all
eight, whatever the form (two statements, either order, or `MinVal1 = MaxVal1 = 1.0f`): cl never drops the redundant
store by itself. `CCarCtrl::TestCollisionBetween2MovingRects` (425b30): 14 aligned lines, three hunks of one to two
instructions each, with a frame slot 4 bytes off as well.

**Try:** read each arm of the original by itself and write only the stores it has. There the four "too late" arms
(the crossing computed, but after this step) set only the minimum, `MinVal1 = 1.0f;`, and the four "moving away" arms
set both, as Android's do. The function matched with that and Android's separate statements, and the frame slot came
right with it. `MinVal1 = MaxVal1;` gives the same code as `MinVal1 = 1.0f;` there (cl knows the value), so the
binary can't say which of those two it was. Android's compiler drops redundant stores, so its decompilation is
symmetrical where the source may not have been: when a draft differs by a store or a reload of a constant in an
arm, count the arms that have it in the original before trying forms of the statement. Mixed forms tuned arm by arm
(a chained assignment here, two statements there) had fixed which copy of an arm cl kept and hid that the statement
itself was the extra.
