# 2026-11-14 23:01 top9: rank 9 of the game drafts, and UpdateCarAI's two pool sites

Re-ranked every cl 13 game draft on main after the GetPosition switch (#2520), CVector form A, the Min/Max switch, the
Camera/PedGroup DWARF declarations and the removal of the pads, with `tools/rank-drafts.py --part Game` (88 drafts,
~20 s). Against worklist-8 only six moved: 430050 GenerateOneRandomCar 10 -> 1 masked instructions (#2511),
41da30 CCarAI::UpdateCarAI 64 -> 14 (139 -> 8 bytes), 51b850 Process_DW_BirdyCam 95 -> 80, 738b20
CProjectileInfo::Update 175 -> 172 and 457410 CPickup::Update 284 -> 281 closer; 527fa0 CamControl 650 -> 655 farther;
512b10 matched in #2520. Every other draft has the same count and bytes as before.

Worked 41da30 (the others in reach were Camera.cpp's, claimed by idasched/idajmp, or unchanged and already precisely
blocked in their comments). Its 8 bytes are two slot swaps of GetPosition() pointers at MISSION_APPROACHPLAYER_CLOSE
and the ESCORT close cases. With frame-model.py's `original` the swapped pairs are the x term's two GetPosition()
temporaries; the commute log ranks those by their C2 numbers mod 4, and the pool kit's symbol log (copied into the
worktree's build/pool, hk.py with `sym free`) gives the numbers: 3838/3839 and 4198/4199, where the original needs the
first at 3 mod 4. One more held c1 number in the pool starting at 3808 (KILLPED_FARAWAY to APPROACHPLAYER_FARAWAY)
would do both sites at once. Probes (a dead Sqrt, a used Sqrt of locals, a named local, Android's ternary and `&`)
didn't add one or moved everything: what holds a c1 number is in the new symptom file. No natural source found yet;
the analysis is in the draft's comment.

Tools: the pool kit's hk.py/lc.sh need their W paths edited when copied (hk.py's W is three directories up); the
patched logging C2.DLL stays in the worktree's build/logging-cl until restored from build/pool/C2.DLL.logging-orig.
