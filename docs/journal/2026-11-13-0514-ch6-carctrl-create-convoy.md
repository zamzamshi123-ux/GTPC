# 2026-11-13: carctrl.cpp's CreateConvoy (ch6)

**Done** (#27): `CCarCtrl::CreateConvoy` (42c740, 1,168 bytes) matches and is accepted (FAKEMATCH #2135).

- The draft was Android's text and 908 bytes off: the original keeps 0 in ebp for the whole function and ours had no
  zero register. One of the original's uses of ebp is a float store, the new car's speed clamped to zero after a
  `< 0.0f` test. Written as that `if` in place of `MAX(ActualSpeed, 0.0f)`, the zero is in ebp everywhere (496 bytes).
- The rest was the collision test: `if (!Num) { set the car up } else { delete }`, the order the original lays the two
  arms out in, where Android has `if (Num) { delete } else { ... }`.

**Learned** (docs/symptoms/2026-11-13-0514-*): a constant's register can hang on one store in a loop that the source
writes as a float; the list of the register's stores in the original is what to read, as the constants log had the constant
at 30 references with the macro already.

**Decided:** both forms are tagged under one issue, as they're a rewritten macro and a reordered if/else, with the
binary's evidence for each in the issue.

**Next:** carctrl.cpp's drafts not touched by ch6: `TestCollisionBetween2MovingRects` (425b30), `PickNextNodeToChaseCar`
(426ef0) and `PickNextNodeRandomly` (42de80). The same two readings are worth a pass over them: MAX/MIN macros against
the original's compare, and which arm of each if/else comes first.
