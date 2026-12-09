# "the precompiled header didn't compile:" with no output can be another wine's server on the prefix

Family: tools

**Symptom:** build.py stops at once with `the precompiled header didn't compile:` and nothing after the colon. ptr
(#3650) hit it after a run of `tools/logging-cl.py` compiles in the same worktree: a wineserver from the system's
wine (`/usr/bin/wineserver`) was still running on the worktree's `deps/wine` prefix, and the devenv's wine that
build.py runs refused to talk to it, `version mismatch 972/930` (the two wines' server protocol versions). build.py's
message prints only the end of the compile's stdout (`result.stdout[-2000:]`), and the mismatch isn't there.

**Try:** look for a wineserver on the prefix whose binary isn't the devenv's (`ps -eo pid,args | grep wineserver`),
kill it and build again; ptr's build matched after that. ptr also found that logging-cl.py compiles run in parallel
fail, so its pv.py runs them one at a time (`-j 1`): run logging compiles serially, and check for a leftover server
when build.py fails like this after them.
