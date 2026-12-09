# 2026-11-14: scr2, the script units' drafts with the colour and blocks logs

## Done

- **CRunningScript::ProcessCommands200To299 (469390) matches**: IS_CAR_DEAD stores its TRUE in each arm instead of
  before the vehicle test, so cross-jumping keeps IS_PLAYER_DEAD's flag tail as the original does (symptom of this
  time). All 22 differing instructions were the tails of five other cases.
- **CTheScripts::AddToListOfConnectedLodObjects (470980) is dual**: loop and free_index get their values at the top,
  before the two GetIndex reads, and a `while` loop steps the counter (symptom of this time); Steam's VC10 copy gave
  their order.
- **CRunningScript::ProcessCommands1200To1299 (48b590) matches with nine unused locals** (FAKEMATCH #2351): 1289's two
  squares need nine more symbol numbers ahead of them; 9-14 all work now that #2286 gave the frame the original's slots.
- ProcessCommands1100To1199 (48a320): note only. operator- with GetCoors's temporary misses inlining by one point
  (early 14, limit inlS + 5 = 14).

## Learned

- A masked diff of 22 instructions spread over five cases came from one case: read the blocks log's `kept jmp@` to find
  the copy every merge goes to before trying forms case by case.
- Where a value is set in the source decides its live range even when the scheduler moves its store; the colour log
  showed the counter's range too short (no conflicts with esi/edi), which pointed at the initialisation.
