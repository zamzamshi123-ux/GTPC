# A `pgrep -f` wait loop never ends, as it matches its own shell's command line, so wait on a captured PID

Family: tools

**Symptom:** a wait for a background build or trial, written as `until ! pgrep -f "build.py"; do sleep 30; done` (or
`while pgrep -f ...`), never returns, though the job finished long ago. pcc's ran 30 minutes before it was killed
(2026-11-27), and pgp's wait hung the same way. `pgrep` leaves itself out of its matches, but not the shell running the
loop, and that shell's command line (`bash -c 'until ! pgrep -f "build.py" ...'`) contains the pattern, so there's
always one match. It's the same trap as [docs/decompiling.md](../decompiling.md#the-build-the-tools-and-the-toolchain-tools)'s
`pkill -f` row, where the pkill's own shell was what died.

**Try:** wait on the PID you started:

```bash
python3 tools/build.py > log 2>&1 &
pid=$!
wait "$pid"                                  # same shell
while kill -0 "$pid" 2>/dev/null; do sleep 30; done   # another shell, given the PID
```

If all you have is a pattern, use one the loop's own command line can't match: `ps -eo pid,args | awk '/[b]uild.py/'`
(the bracket keeps awk's own line, and the shell's, from matching), or `pgrep -f` with a pattern the loop doesn't
spell out. And where an agent's sandbox gives each command its own process namespace (zsrv's agents' does, and
their Wine builds run outside it), a sandboxed `ps` or `pgrep` doesn't see an unsandboxed job at all, so a sandboxed
wait loop on it ends at once. That's the opposite mistake, and the fix is the first one: `wait` in the shell that
started the job.

**A kill by pattern hits other agents' jobs** (cmb, 2026-11-27 ~23:50Z). The same match runs the other way for
`kill`. When cmb stopped its own gates, it killed what matched its filter on `cwprobe.py --repo`. That also matched
ehs2's cwprobe (PID 2558162, started by `fm/ehs2/kit/gates.sh final2` in `.wt/ehs2`), because every agent runs the
same tool with the same flags and only the worktree path differs. ehs2 had to re-run that gate step (its
`g/final3-cw.json`, 00:20Z). Unsandboxed, every agent's jobs are in one process table, so a pattern that is unique in
your own shell isn't unique there. The rule since then:

- Kill only processes you started, by a PID you captured when you started them (`pid=$!`, or the agent's own
  background-task id).
- If you have to find one by listing (`ps -eo pid,args`), check before the kill that its full arguments name your own
  worktree (`.wt/<you>`) or your own scratch (`fm/<you>`).
- Never `pkill -f` or `kill $(pgrep -f ...)` on a tool's name or flags.
