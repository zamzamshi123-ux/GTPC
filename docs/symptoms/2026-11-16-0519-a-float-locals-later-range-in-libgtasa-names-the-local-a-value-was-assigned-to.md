# A float local's later range in libGTASA's location list names the local a value was assigned to

Family: locals

**Symptom:** a sorted frame off by whole groups of 4-byte slots, the draft's instructions the original's: in
`CVehicle::FlyingControl` (6d85f0) 377 lines off unmasked against 46 with the frame masked, three locals each in
another slot (fRudderForceMag, fTailPlane, fForceOffset) and a slot of 4-byte temporaries sorted below two vector
slots where the original has it above them.

**Try:** dump the misplaced locals' location lists (`llvm-dwarfdump --name=X lib/armeabi-v7a/libGTASA.so`) and look
for a range that starts after the local's own statements, at another statement's last instruction. fRudderForceMag's
list has `d0` from line 3642's `vcvt` (the Dodo's lift, which the draft kept in fTailPlane) to the ApplyMoveForce,
and the line's columns have a 15-character operand at 53: the lift is `fRudderForceMag = ...`. fForceOffset's list
starts as the constant 0 (`float fForceOffset = 0.0f;`), and line 4001's MIN is at column 21, one past
`fForceOffset = `: the upright arm stores the negated clamp (`fForceOffset = -MIN(...)`), and line 4002's operand at
53 is fForceOffset again. Both together put every local in the original's slot (377 -> 64; the rest is colouring).
