# A wait loop on a line a job never prints polls on after the job ends, so wait on the job and check the pattern against its output first

Family: tools

**Symptom:** a background wait written as `until grep -q PATTERN job.out; do sleep 5; done` (or `until [ -e FILE ]`)
never returns, though the job it waits for has finished. bank's (2026-11-27, #3750's payment menu) ran from 13:50:43Z
until 14:14Z, when its agent stopped it by hand: its pricing batch had written its last line at
13:50:49Z, but the loop waited for `ControllerConfig.*Pad_B`, and the batch prints the lot first and the unit
second:

```text
Pad_B                        ControllerConfig model   40 measured -40  (failed 0; ...
```

`grep -c "ControllerConfig.*Pad_B"` on that output is 0, so the loop could never end by itself. It isn't
[11-27-1301](2026-11-27-1301-a-pgrep-f-wait-loop-never-ends-as-it-matches-its-own-shells-command-line-so-wait-on-a-captured-pid.md)'s
trap (there the pattern matches too much, here too little), and the cure is the same: a wait that ends when the
job ends. The same agent also started a second copy of its whole base chain (build, cwprobe `--full`, cwbase) on the
same worktree while the first ran, and had to kill it (13:34Z): a lost wait invites a re-run.

**Try:**
- Wait on the job, not on its output: `wait "$pid"` in the shell that started it, or the agent's own background-task
  notice, which comes when the command exits.
- If a line is really what you need, test the pattern against a line the job has already printed, or against the
  script's `print` format, before arming the loop, and give the loop an end: `until grep -q P out || ! kill -0 "$pid";
  do sleep 5; done`.
- Write a done-file as the job's last step (bank's `kit/base.sh` ends with `echo done > base-$H.done`) and wait on that
  name, spelt from the same variable the job uses.
- Don't start a job again because its wait went quiet: look for it first (`ps -eo pid,args | awk '/[c]wprobe/'`,
  unsandboxed where the job runs outside the sandbox, as doc64's file says).

**Seen again** (inc2, 2026-11-27, #4283's gates, from its transcript): `until grep -q "fixed" g/final/times; do sleep
5; done`, armed at 19:40:31Z, ran until the coordinator had it stopped at 20:30:28Z. The gate script appends pairreg's
lines, which print `FIXED` in capitals, and `grep -c fixed` on the finished file is 0. Two things made it worse:
- **Re-armed waits pile up.** A foreground `until grep ...` wait, even one given a 600000 ms timeout, was moved to the
  background after 180 s, kept polling, and the agent armed the same wait again: nine `until grep -q "^done"` loops on
  the same file between 19:41Z and 20:17Z, four of them moved to the background after 180 s and one so that a message
  could reach the agent. inc2's own list at 20:30Z
  named 21 background tasks, 9 of them stopped by hand; the coordinator had to ask twice.
- **The wait outlived the worktree.** `.wt/inc2` had been removed by then; the loop kept reading a scratch file.

So before arming a wait, `grep -c` the pattern in a finished copy of the same output, case included (or use `grep
-qi`); when a wait is moved to the background, wait for that one's notice and don't arm another; and stop every wait
and Monitor before handing back. The same round, hld2's `while kill -0 $pid` ran in the sandbox, which can't see an
unsandboxed job's PID, and returned at once: wait where the job runs, or on a file the job writes last.

**Seen again, as two runs in one worktree** (evh3, 2026-11-28, #4306's gates; zsrv's scratch `fm/evh3/g/`). evh3
started its gate script unsandboxed with `nohup … &` and saved the PID (`gates.pid`, 3899907). Then it checked the
job from a sandboxed shell. A sandboxed `kill -0` or `ps` can't see an unsandboxed PID (doc64's
[11-27-1301](2026-11-27-1301-a-pgrep-f-wait-loop-never-ends-as-it-matches-its-own-shells-command-line-so-wait-on-a-captured-pid.md)),
so the job looked dead and evh3 started a second run. Both wrote the same build/ and the same `g/final/` from
04:01Z:

- `g/final/times` has every line twice and two `done` lines (04:18:27Z and 04:19:30Z);
- `--nonmatching` failed with a missing `build/src/src_RenderWare_driver_common_baprocfp.ml.obj`, in the build/ both
  runs were writing.

The whole of `g/final` was invalid. `g/final2`, one clean run (04:19:37-04:28:08Z), is what #4306 reports. The rule
since (2026-11-28):

- Start a long run with the agent's own background task (`run_in_background`), not `nohup … &`. Its notice comes
  when the command exits.
- Wait on it from an unsandboxed shell, or on a file the job writes last.
- Never start a second run in a worktree while one may still be live. A quiet wait isn't a dead job: look first, from
  where the job runs.
