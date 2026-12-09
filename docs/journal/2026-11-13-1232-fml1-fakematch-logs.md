# 2026-11-13: FAKEMATCH workarounds read off the logging compiler (fml1)

**Done:** worked fmlogA.tsv from the top (fml3 took it from the bottom), skipping issues Almamu filed in the last day,
pads, static helpers and count-fragile functions. Each workaround was logged with and without its change.
- #764 (CWeather::AddRain), #1804 (sub_4C8B00), #712 (GetLocalPositionToOpenCarDoor): the leftover `test`/`fnstsw`/load
  is a branch the cross-jumper merged after register allocation (symptom 2026-11-13-1231-a-test-with-no-jump-*), so
  the identical arms are the original's form. Tags dropped.
- #984: both split `||`s are two calls in the source: 644360's two CreateSubTask calls (cl's tail copy refuses blocks
  with calls), and 6422c0's second arm reloads the intelligence pointer before the tail that `merge tail n=9` joins.
- #1114 (CBike::FixHandsToBars): the closing `return;` is the original's second destructor exit; without it the block
  log has no second copy (the end's `copy` is refused, cost 21 against 20).
- #625 (ParseHeap): the `inc` and `dec` both run in the original (#2097's rule).
- #1751: Die/WaitForBus's NULL stores are the original's (symptom 2026-11-13-1231-a-null-returned-*); the issue's three
  other functions keep their tags, as there only a register changes.
- #1590 (CBoat::AddWakePoint): Android's form matches on current main; the fSpeed local is gone.
- #2099 (CEntity::PreRender) and #1640 (ProcessSwingingDoor), not fixed: both are a commute sort of two reads through
  pointer temporaries, whose hash keeps only the temporary's number mod 8. PreRender's x product needs its first
  factor's temporaries at n ≡ 2 or 5 (mod 8) (3n mod 8 = 6 or 7); they sit in the late pools (512+), so the count of
  locals anywhere in the function moves them (probes at the very end work). ProcessSwingingDoor's needs m_vecMoveSpeed's
  temporary at 0-5 (mod 8); Android's `= {0,0,0}` gives 398.

**Learned:** symptoms 2026-11-13-1231-*.

**Next:** the rest of fmlogA.tsv (from #2055 down to #1188 not yet logged here, and the bigger #2006, #1273, #1028).
