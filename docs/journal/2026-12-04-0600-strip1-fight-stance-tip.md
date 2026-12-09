# 2026-12-04: punching then tipping at the strip club freezes CJ (#4953, strip1)

**Report.** The user, on the Linux port: in the Pig Pen (LASTRIP, area 2), "if I punch and then give money the player
gets stuck". The lock clears on its own after a few seconds.

**Reproduced headless** with a scratch hook (never committed): slot 0 of a copy of the user's save, CJ walked through
the Pig Pen's door at 2421.5, -1220.7, then put at 1214.3, -6.4 near the stripper on the side stage, $5000. The pad was
injected in `CPad::UpdatePads`: a punch (circle, the on-foot fire), then the tip (triangle, `IS_BUTTON_PRESSED 0 15`
in stripw.scm). Each frame the hook logged CJ's tasks (primary, secondary), ped state, `DisablePlayerControls`, the
anims, and the first run of every command of the `str*` scripts (all of them in a window).

**What happens.**
- The punch leaves `CTaskSimpleFight` (1016) as the secondary attack task, idling in the stance (anim e66d655a).
- stripw.scm sees the tip (CJ stopped, money > 19, within 4 m of the stripper, triangle) and sets a global. The club's
  main.scm script (`strip`) then runs `SET_PLAYER_CONTROL 0 off` and `TASK_TURN_CHAR_TO_FACE_CHAR` (CJ, the stripper),
  loops on `GET_SCRIPT_TASK_STATUS` until it's finished, then gives `TASK_PLAY_ANIM_NON_INTERRUPTABLE` (PUN_CASH),
  takes $20, and gives the controls back.
- The turn task's status stayed 0 (EVENT_STAGE) for the whole lock. `GivePedScriptedTask` gives the player a
  `CEventScriptCommand`, and `CTaskSimplePlayerOnFoot::MakeAbortable(URGENT)` returns false for events of a lower
  priority than `E_PRIORITY_IN_AIR` while a secondary attack task exists. The event waits until the fight task ends.
- The stance ends only from the player's controls (gone) or when `m_nIdleCounter > m_nIdlePeriod`
  (`PLAYER_FIGHT_IDLE_PERIOD`, 2000). The counter adds `GetTimeElapsedInMilliseconds()`, so at 600 fps (1.67 ms
  steps, 1 ms counted) the stance took 3.1 s, and above 1000 fps it adds 0 and never ends. #4950 (#4943) makes the
  count exact under GTA_FIXES.
- Frame rate also decides whether the tip is taken at all during the stance: `IS_CHAR_STOPPED` (`IsPedStopped`, a zero
  extracted velocity) was false for the whole stance at 25-30 fps and true at 140+ fps. At PC's cap the prompt waits
  for the stance to end, so there's no lock.

**Lock** (controls off to controls back, game seconds; tip taken 0.5 s after the punch):

| build | 25-30 fps | uncapped |
| --- | --- | --- |
| PC hook exe (`build.py --nonmatching`, no fixes), wine | tip not taken during the stance | 3.75 s at 146 fps (stance ends +2.14 s) |
| port, GTASA_FIXES off | tip not taken during the stance | 3.79 s at 140 fps (+2.16 s) |
| port, main with #4950, without this fix | tip not taken during the stance | 3.85 s at 256 fps (+2.17 s) |
| port, this fix | tip not taken during the stance | 2.19 s at 259 fps (+0.50 s) |
| port, before #4950, alone on the machine | - | 4.3 s at ~600 fps (stance 3.1 s after the punch) |
| any build, tip without a punch | 1.76 s | 1.60-1.68 s |

So PC does the same: it's the original's bug, and only uncapped play shows it. #4950 doesn't change the length at
these rates; it only stops the stance growing at 600+ fps and freezing for good above 1000.

**Fix** (GTA_FIXES, `CTaskSimpleFight::ProcessPed`): the player's stance also ends (`MCOMMAND_END_SLOW`, as the
idle timeout does) while the player's pad has controls disabled. Any script or cutscene that takes the controls away
has always kept the player in the stance until the timeout; ending it frees the event at once. The 0.5 s left is the
stance's 2idle anim and the turn.

**gdb recipe** (checked on a stuck CJ in the fixes-off port under gdb: the stance ended when it ran):

```
set $ped = ((void *(*)(int))_Z13FindPlayerPedi)(-1)
set $intel = ((CPed *)$ped)->m_pPedIntelligence
set $fight = ((void *(*)(void *))_ZNK16CPedIntelligence15GetTaskFightingEv)($intel)
print $fight
call ((bool (*)(void *, void *, signed char))_ZN16CTaskSimpleFight12ControlFightEP7CEntitya)($fight, 0, 1)
```

The last line only if `$fight` isn't 0. Each of these symbols is alone at its address in the build.
