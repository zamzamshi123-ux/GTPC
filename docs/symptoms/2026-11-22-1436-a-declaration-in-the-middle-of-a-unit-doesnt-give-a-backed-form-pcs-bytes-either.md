# A declaration in the middle of a unit doesn't give a backed form PC's bytes either

Family: locals

**Symptom:** a FAKEMATCH function where Android's text, which libGTASA backs, compiles a few bytes off PC's.
crY (2026-11-22-1155) showed that no top-of-file or own-stream symbol count changes those bytes, but left the
release orders that only a declaration in the middle of the unit can give (keys from one point on move, the ones
before it don't): 11 of trt's backed-form variants have such orders. crZ (2026-11-22) compiled each of them, on
d20085761, under every such order its own constant table gives today (crY's model, `cwscan.release`, on a fresh
logging compile of the variant, since the keys had moved by +14 since crY's logs): a pad of `extern int` lines (one
key each, checked in the log) just ahead of the first key to move, at file scope. That is ahead of the function for
its string literals (`CPickup::Update`, 45 orders; `TakePhotograph`; `ProcessCommands0To99`), between the two
`static float` tables `fHeliFreq` and `fHeliVol` (`ProcessAIHeli`), or in a header ahead of the class or extern that
holds the key (`TaskAttack.h` for `ProcessPed` and `FightHitCar`'s set, 31 and 16 orders; `Ped.h`, `fx.h`,
`TempColModels.h`, `Sprite.h`, `sprite2d.h`, `script.h`). That was 166 compiles. In every one the target's
difference was the same bytes as with no pad, so a declaration in the middle of the unit doesn't help either.

**Try:** count a backed form's missing piece out of the declarations entirely: neither the count nor the place of
the original's declarations explains these tags. They are the function's own temporaries, paren nodes and inline
shapes (decompiling.md's operand-order and scheduler sections). Kit: `~/.cache/gtasa-pc/research/crZ/` (`spec/mid.py`, `bin/midplan.py` =
the mid-unit orders of a log, `bin/mlog.py` = one logging compile of a variant, `midsweep.txt`, `vres/mid_*`).
