# An unused-locals hit is often a local Android has that the PC draft dropped

Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.

Family: locals

**Symptom:** a draft that matches, or comes much closer, with N `int nUnusedN = 0;` lines at the top of its body
(helpers/tiny7/screen.py, 0 to 47 of them; docs/symptoms/2026-11-12-1540-*). The hit says the original had more valued
locals or symbols than the draft, not where.

**Try:** diff the draft's declarations against Android's function before reaching for the probes. Four of the hits
had a natural cause there:

- `CRunningScript::ProcessCommands2000To2099` (472310, 1 to 12 probes): PC's DISPLAY_TEXT_WITH_FLOAT has no aspect
  correction, so the draft stored the parameters straight into the line. Reading them into Android's `float x, y`
  locals first, and storing those, matches (one of them is enough).
- `FxEmitterBP_c::Render` (4a2c40, 2 or more probes): Android's `const float fadeAreaStart = 2.0f, fadeAreaEnd =
  4.0f;` (PC has no fade) give the same 19 -> 13 instructions as the probes.
- `CPlane::PreRender` (6c94a0): Android's two never-used `CVector vecDamageSkewDirn, vecDamageSkewPos;` shift the
  whole probe sweep by exactly 4, so a declared-only CVector counts like two valued ints (declared-only scalars count
  for nothing: Android's four extra declarations in 472310 changed nothing).
- `CMenuManager::PrintMap` (575130, 9 or 10 probes): Android's `float new_size = ...; return new_size;` in the
  same-file StretchX/StretchY that PrintMap calls 56 times (inlined) takes it from 16 to 8 instructions and makes it
  insensitive to the count (their own copies and every matched caller compile the same). A helper's local counts in
  each inlined copy.

Declared-only scalars and a dead `= NULL` (adds its store) are not it. Where nothing natural turned up after Android's
forms, brackets and named-local variants (`CCarCtrl::PickNextNodeToFollowPath` 427740, 11 or 13 to 17 probes), the
probes stay as a FAKEMATCH (#2104).
