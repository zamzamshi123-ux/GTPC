# A call in one arm cuts a struct field's piece, and a copy written in each arm restores it

Family: locals

**Symptom:** after `if (c) v = a; else v = f(...); CVector w = v;`, the original copies the returned vector with all
three fields in registers (`mov ecx,[eax]; mov edx,[eax+4]; mov eax,[eax+8]` and two stores each), but ours takes a
scratch register for one field (`mov ecx, eax`), which puts the round-robin picks around the calls one turn off.
6513a0 (CTaskUtilityLineUpPedWithCar::ProcessPed): z's field piece weighs 0 where x and y weigh 2.

**What cl 13 does:** the field ranges are dropped and split (ida/constsplit's splithook, helpers/s1d/srun.py). x's and
y's pieces span both arms and the copy block with a read in each (weight 2). In the call arm z's def is followed by a
kill tuple, so its piece there dies at once and the piece reaching the copy block has only two reads (weight 0, never
coloured). The kill comes with the call: with the arm probed into an inline getter z weighs 2. One more integer read of
the field in the other arm or in the copy block (a volatile probe) gives it weight 2 and the original's register;
float reads, self-copies (`v.z = v.z`, `v = v`), a reference alias and other copy spellings fold away. Writing the
copy `w = v;` in EACH arm (w declared in a block opened ahead of the `if`) colours all three fields and gives the
original's registers round both calls; the cross-jumper merges the copies, but the frame is laid out first and counts
both (w's slot +3 references), so the frame moves. **Try:** when a field of a struct copied after a call/no-call
pair is the one that takes a scratch register, count its reads per arm in the split log before trying copy spellings.
