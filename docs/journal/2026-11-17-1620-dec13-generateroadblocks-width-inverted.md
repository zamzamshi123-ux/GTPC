# 2026-11-17: GenerateRoadBlocks with the Width test inverted (dec13)

**Tried:** the one form from the draft's notes that had only been tried on a replica (rb1): the pNode->Width test
inverted on the real text, so the paired search comes first and the Width arm goes in the else. 315 masked, against
74: cl keeps the arms in text order, so the paired search is laid before the Width arm, and the chain (the outer else's
store and the script road block) is still last. Recorded in the draft's notes; the code is unchanged.

**Next:** nothing new to try from the text. The notes' requirement still stands: a jump-only block on the outer test's
edge to the else arm, laid between the Width arm and the paired search before the late layout pass.
