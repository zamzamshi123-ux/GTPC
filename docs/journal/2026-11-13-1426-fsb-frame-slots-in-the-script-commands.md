# fsb: stack-slot drafts with the frame model (2026-11-13)

Targets from the coordinator: the "slots" rows of nearmiss/triage.txt, starting with tri5's leads on the script
commands. Four script drafts match; ProcessBuoyancy and sub_70fae0 are narrowed down; GenerateOneRandomCar was only
looked at.

- **46d050 CRunningScript::ProcessCommands1800To1899 matches**: 1814's radius is a block-local `Radius` (tri5's split),
  and the fourth `pSecondPed` reference tri5's simulation needed is 1873's: the fleeing-from ped is `pSecondPed`, not
  `pPed`. `original` already put 1873's `pPed` at the same offset as `pSecondPed`; renaming those two references in the
  walk gave all five 4-byte groups in the model, and the compile matched on the first try.
- **496e00 ProcessCommands1700To1799 matches**: on a realigned diff, `original` showed one `temp_float` store at another
  offset than the rest, the offset `Radius` has: 1731 (GET_NUMBER_OF_FIRES_IN_RANGE) reads its range into `Radius`.
- **474900 ProcessCommands2200To2299 matches**: no reference change helps (19 of 25 groups); making 2208's
  `pNearestEffect`/`pNearestEntity` live with NewX/NewY/NewZ in the model gives all of them. Declared at the top of a
  block opening the case, before `CollectParameters`, and set to NULL before the search, the frame grows to the
  original's 0x168.
- **47a760 ProcessCommands2500To2599 matches**: the same lever for 2530's `CustomPlateString` (declaring it at the top of
  the inner block, after `CollectParameters`, changed nothing; before it, the frame is the original's), then 2533's
  x87 order needs all three colour conversions split as the blue one already was. Symptom
  2026-11-13-1426-an-address-passed-locals-lifetime-starts-with-its-block.
- **6a8c00 ProcessBuoyancy**: the model needs exactly one change, the GetSpeed result not live with the two damage
  calculators; five forms of the call (discarded, named in the if, in the loop body, at the top) leave it live. Open.
- **70fae0 sub_70fae0**: the original has separate indices for the points loop and the triangle loop; with that and
  vecOrigin/vecTip not live with vecFar* the model reaches 21 of 27 groups. Open.
- **430050 GenerateOneRandomCar**: 3882 bytes, code and data differ as well as the frame; not attempted.

`frame-model.py original` lines operands up by address, so it loses them once a displacement changes size (165 of 226
in 474900); pairing the diff's columns by instruction text first fixes that (226 of 226). Helpers in
/home/owner/.cache/gtasa-pc/helpers/fsb/: realign.py, whichref.py (each reference with its original offset and source
line), var.py/var1.py (text variants through try-func), varlog.py (variants through the logging compiler, printing the
4-byte slots), livesearch.py (live-pair additions scored against the original's groups), lc.sh.
